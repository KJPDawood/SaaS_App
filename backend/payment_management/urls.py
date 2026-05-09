from django.urls import path
from .views import PaymentListCreateView, PaymentDetailView, ItemLedgerListCreateView, ItemLedgerDetailView

urlpatterns = [
    path('payments/', PaymentListCreateView.as_view(), name='payment-list'),
    path('payments/<int:pk>/', PaymentDetailView.as_view(), name='payment-detail'),
    path('item-ledger/', ItemLedgerListCreateView.as_view(), name='item-ledger-list'),
    path('item-ledger/<int:pk>/', ItemLedgerDetailView.as_view(), name='item-ledger-detail'),
]