from django.urls import path
from .views import PurchaseListCreateView, PurchaseDetailView, PurchaseItemListCreateView, PurchaseItemDetailView

urlpatterns = [
    path('purchases/', PurchaseListCreateView.as_view(), name='purchase-list'),
    path('purchases/<int:pk>/', PurchaseDetailView.as_view(), name='purchase-detail'),
    path('purchase-items/', PurchaseItemListCreateView.as_view(), name='purchase-item-list'),
    path('purchase-items/<int:pk>/', PurchaseItemDetailView.as_view(), name='purchase-item-detail'),
]