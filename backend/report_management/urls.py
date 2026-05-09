from django.urls import path
from .views import (
    SalesReportView, PurchaseReportView, PaymentReportView,
    MonthlySalesReportView, MonthlyPurchasesReportView,
    TopSellingItemsView, VendorPerformanceView, ClientPurchasesView,
    InventoryReportView, ProfitLossReportView
)

urlpatterns = [
    path('reports/sales/', SalesReportView.as_view(), name='sales-report'),
    path('reports/purchases/', PurchaseReportView.as_view(), name='purchase-report'),
    path('reports/payments/', PaymentReportView.as_view(), name='payment-report'),
    path('reports/sales/monthly/', MonthlySalesReportView.as_view(), name='monthly-sales-report'),
    path('reports/purchases/monthly/', MonthlyPurchasesReportView.as_view(), name='monthly-purchases-report'),
    path('reports/items/top-selling/', TopSellingItemsView.as_view(), name='top-selling-items'),
    path('reports/vendors/performance/', VendorPerformanceView.as_view(), name='vendor-performance'),
    path('reports/clients/purchases/', ClientPurchasesView.as_view(), name='client-purchases'),
    path('reports/inventory/', InventoryReportView.as_view(), name='inventory-report'),
    path('reports/profit-loss/', ProfitLossReportView.as_view(), name='profit-loss-report'),
]