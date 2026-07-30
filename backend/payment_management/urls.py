from django.urls import path
from .views import (
    PaymentListCreateView, PaymentDetailView,
    CashBookListCreateView, CashBookDetailView,
    GeneralLedgerListCreateView, GeneralLedgerDetailView,
    ItemLedgerListCreateView, ItemLedgerDetailView
)

urlpatterns = [
    path('payments/', PaymentListCreateView.as_view(), name='payment-list'),
    path('payments/<int:pk>/', PaymentDetailView.as_view(), name='payment-detail'),
    path('cashbook/', CashBookListCreateView.as_view(), name='cashbook-list'),
    path('cashbook/<int:pk>/', CashBookDetailView.as_view(), name='cashbook-detail'),
    path('general-ledger/', GeneralLedgerListCreateView.as_view(), name='general-ledger-list'),
    path('general-ledger/<int:pk>/', GeneralLedgerDetailView.as_view(), name='general-ledger-detail'),
    path('item-ledger/', ItemLedgerListCreateView.as_view(), name='item-ledger-list'),
    path('item-ledger/<int:pk>/', ItemLedgerDetailView.as_view(), name='item-ledger-detail'),
]