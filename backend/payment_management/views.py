from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Payment, ItemLedger
from .serializers import PaymentSerializer, ItemLedgerSerializer

class PaymentListCreateView(generics.ListCreateAPIView):
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role in ['client', 'vendor']:
            return Payment.objects.filter(who_paid=user) | Payment.objects.filter(client_vendor=user)
        elif user.role == 'admin':
            return Payment.objects.all()
        return Payment.objects.none()

class PaymentDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role in ['client', 'vendor']:
            return Payment.objects.filter(who_paid=user) | Payment.objects.filter(client_vendor=user)
        elif user.role == 'admin':
            return Payment.objects.all()
        return Payment.objects.none()

class ItemLedgerListCreateView(generics.ListCreateAPIView):
    queryset = ItemLedger.objects.all()
    serializer_class = ItemLedgerSerializer

class ItemLedgerDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ItemLedger.objects.all()
    serializer_class = ItemLedgerSerializer
