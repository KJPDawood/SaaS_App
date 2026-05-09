from django.urls import path
from .views import SaleListCreateView, SaleDetailView, SaleItemListCreateView, SaleItemDetailView

urlpatterns = [
    path('sales/', SaleListCreateView.as_view(), name='sale-list'),
    path('sales/<int:pk>/', SaleDetailView.as_view(), name='sale-detail'),
    path('sale-items/', SaleItemListCreateView.as_view(), name='sale-item-list'),
    path('sale-items/<int:pk>/', SaleItemDetailView.as_view(), name='sale-item-detail'),
]