from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from akounto.permissions import IsVendor, IsAdmin, IsPurchaseCreatorOrAdmin
from .models import Purchase, PurchaseItem
from .serializers import PurchaseSerializer, PurchaseItemSerializer

class PurchaseListCreateView(generics.ListCreateAPIView):
    serializer_class = PurchaseSerializer
    permission_classes = [IsAuthenticated, IsVendor]
    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]
    search_fields = ['vendor__username', 'id']
    ordering_fields = ['date', 'total', 'id']
    ordering = ['-date']
    filterset_fields = ['vendor']

    def get_queryset(self):
        user = self.request.user
        if user.role == 'vendor':
            return Purchase.objects.filter(vendor=user)
        elif user.role == 'admin':
            return Purchase.objects.all()
        return Purchase.objects.none()

    def create(self, request, *args, **kwargs):
        data = request.data.copy()
        data['vendor'] = request.user.id
        items_data = data.pop('items', [])
        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        purchase = serializer.save()
        for item_data in items_data:
            item_data['purchase'] = purchase.id
            item_serializer = PurchaseItemSerializer(data=item_data)
            item_serializer.is_valid(raise_exception=True)
            item_serializer.save()
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

class PurchaseDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = PurchaseSerializer
    permission_classes = [IsAuthenticated, IsPurchaseCreatorOrAdmin]

    def get_queryset(self):
        user = self.request.user
        if user.role == 'vendor':
            return Purchase.objects.filter(vendor=user)
        elif user.role == 'admin':
            return Purchase.objects.all()
        return Purchase.objects.none()

class PurchaseItemListCreateView(generics.ListCreateAPIView):
    queryset = PurchaseItem.objects.all()
    serializer_class = PurchaseItemSerializer
    permission_classes = [IsAuthenticated]

class PurchaseItemDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = PurchaseItem.objects.all()
    serializer_class = PurchaseItemSerializer
    permission_classes = [IsAuthenticated, IsPurchaseCreatorOrAdmin]
