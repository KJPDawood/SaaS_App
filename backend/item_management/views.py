from rest_framework import generics
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import Item
from .serializers import ItemSerializer

class ItemListCreateView(generics.ListCreateAPIView):
    serializer_class = ItemSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Item.objects.all()

    def perform_create(self, serializer):
        user = self.request.user
        if user.is_authenticated and user.role == 'vendor':
            serializer.save(vendor=user)
        else:
            serializer.save(vendor_id=1)  # Default vendor

class ItemDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ItemSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        return Item.objects.all()
