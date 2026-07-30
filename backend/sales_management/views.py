import json

import json

from django.utils import timezone
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from akounto.permissions import IsSaleRelatedOrAdmin
from item_management.models import Item
from .models import Sale, SaleItem
from .serializers import SaleSerializer, SaleItemSerializer

class SaleListCreateView(generics.ListCreateAPIView):
    serializer_class = SaleSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]
    search_fields = ['client__username', 'vendor__username', 'bill_number']
    ordering_fields = ['date', 'total', 'bill_number']
    ordering = ['-date']
    filterset_fields = ['client', 'vendor']

    def get_queryset(self):
        user = self.request.user
        if user.role == 'client':
            return Sale.objects.filter(client=user)
        elif user.role == 'vendor':
            return Sale.objects.filter(vendor=user)
        elif user.role == 'admin':
            return Sale.objects.all()
        return Sale.objects.none()

    def create(self, request, *args, **kwargs):
        data = request.data.copy()
        items_data = data.pop('items', [])
        if isinstance(items_data, str):
            try:
                items_data = json.loads(items_data)
            except ValueError:
                items_data = []

        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)

        if items_data:
            first_item_id = items_data[0].get('item')
            vendor = None
            if first_item_id:
                first_item = Item.objects.filter(pk=first_item_id).first()
                if first_item:
                    vendor = first_item.vendor
            for item_data in items_data:
                item_id = item_data.get('item')
                if item_id and vendor:
                    item = Item.objects.filter(pk=item_id).first()
                    if item and item.vendor != vendor:
                        return Response({'detail': 'All items in a sale must belong to the same vendor.'}, status=status.HTTP_400_BAD_REQUEST)

            if vendor is None:
                return Response({'detail': 'Unable to determine vendor from sale items.'}, status=status.HTTP_400_BAD_REQUEST)
        else:
            vendor = None

        if not data.get('bill_number'):
            data['bill_number'] = f"B{timezone.now().strftime('%Y%m%d%H%M%S%f')}"

        sale = serializer.save(client=request.user, vendor=vendor)
        for item_data in items_data:
            item_data = dict(item_data)
            item_data['sale'] = sale.id
            item_serializer = SaleItemSerializer(data=item_data)
            item_serializer.is_valid(raise_exception=True)
            item_serializer.save()
        response_serializer = self.get_serializer(sale)
        headers = self.get_success_headers(response_serializer.data)
        return Response(response_serializer.data, status=status.HTTP_201_CREATED, headers=headers)

class SaleDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = SaleSerializer
    permission_classes = [IsAuthenticated, IsSaleRelatedOrAdmin]

    def get_queryset(self):
        user = self.request.user
        if user.role == 'client':
            return Sale.objects.filter(client=user)
        elif user.role == 'vendor':
            return Sale.objects.filter(vendor=user)
        elif user.role == 'admin':
            return Sale.objects.all()
        return Sale.objects.none()

class SaleItemListCreateView(generics.ListCreateAPIView):
    queryset = SaleItem.objects.all()
    serializer_class = SaleItemSerializer
    permission_classes = [IsAuthenticated]

class SaleItemDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = SaleItem.objects.all()
    serializer_class = SaleItemSerializer
    permission_classes = [IsAuthenticated, IsSaleRelatedOrAdmin]
