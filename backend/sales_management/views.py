from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Sale, SaleItem
from .serializers import SaleSerializer, SaleItemSerializer

class SaleListCreateView(generics.ListCreateAPIView):
    serializer_class = SaleSerializer
    permission_classes = [IsAuthenticated]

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
        data['client'] = request.user.id  # Assume client is placing order
        items_data = data.pop('items', [])
        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        sale = serializer.save()
        for item_data in items_data:
            item_data['sale'] = sale.id
            item_serializer = SaleItemSerializer(data=item_data)
            item_serializer.is_valid(raise_exception=True)
            item_serializer.save()
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

class SaleDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = SaleSerializer
    permission_classes = [IsAuthenticated]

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

class SaleItemDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = SaleItem.objects.all()
    serializer_class = SaleItemSerializer
