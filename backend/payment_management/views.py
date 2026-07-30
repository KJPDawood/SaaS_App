from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.filters import SearchFilter, OrderingFilter
from django.db import transaction
from django_filters.rest_framework import DjangoFilterBackend
from akounto.permissions import IsOwnerOrAdmin
from .models import Payment, CashBook, GeneralLedger, ItemLedger
from .serializers import PaymentSerializer, CashBookSerializer, GeneralLedgerSerializer, ItemLedgerSerializer

class PaymentListCreateView(generics.ListCreateAPIView):
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]
    search_fields = ['who_paid__username', 'client_vendor__username', 'description']
    ordering_fields = ['date', 'amount', 'method']
    ordering = ['-date']
    filterset_fields = ['method', 'entry']

    def get_queryset(self):
        user = self.request.user
        if user.role in ['client', 'vendor']:
            return Payment.objects.filter(who_paid=user) | Payment.objects.filter(client_vendor=user)
        elif user.role == 'admin':
            return Payment.objects.all()
        return Payment.objects.none()

    def perform_create(self, serializer):
        with transaction.atomic():
            payment = serializer.save()
            payment.create_ledger_entries(created_by=self.request.user)

class PaymentDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin]

    def get_queryset(self):
        user = self.request.user
        if user.role in ['client', 'vendor']:
            return Payment.objects.filter(who_paid=user) | Payment.objects.filter(client_vendor=user)
        elif user.role == 'admin':
            return Payment.objects.all()
        return Payment.objects.none()

class CashBookListCreateView(generics.ListCreateAPIView):
    serializer_class = CashBookSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]
    search_fields = ['reference', 'description']
    ordering_fields = ['date', 'amount', 'entry']
    ordering = ['-date']
    filterset_fields = ['entry', 'method']

    def get_queryset(self):
        if self.request.user.role == 'admin':
            return CashBook.objects.all()
        return CashBook.objects.filter(created_by=self.request.user)

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class CashBookDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = CashBookSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin]

    def get_queryset(self):
        if self.request.user.role == 'admin':
            return CashBook.objects.all()
        return CashBook.objects.filter(created_by=self.request.user)

class GeneralLedgerListCreateView(generics.ListCreateAPIView):
    serializer_class = GeneralLedgerSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]
    search_fields = ['account', 'description']
    ordering_fields = ['date', 'amount', 'entry']
    ordering = ['-date']
    filterset_fields = ['entry']

    def get_queryset(self):
        if self.request.user.role == 'admin':
            return GeneralLedger.objects.all()
        return GeneralLedger.objects.filter(created_by=self.request.user)

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class GeneralLedgerDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = GeneralLedgerSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin]

    def get_queryset(self):
        if self.request.user.role == 'admin':
            return GeneralLedger.objects.all()
        return GeneralLedger.objects.filter(created_by=self.request.user)

class ItemLedgerListCreateView(generics.ListCreateAPIView):
    queryset = ItemLedger.objects.all()
    serializer_class = ItemLedgerSerializer
    permission_classes = [IsAuthenticated]

class ItemLedgerDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ItemLedger.objects.all()
    serializer_class = ItemLedgerSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin]
