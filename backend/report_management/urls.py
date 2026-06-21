from django.urls import path
from .views import (
    SalesReportView, PurchaseReportView, PaymentReportView,
    MonthlySalesReportView, MonthlyPurchasesReportView,
    TopSellingItemsView, VendorPerformanceView, ClientPurchasesView,
    InventoryReportView, ProfitLossReportView,
    ReportListCreateView, ReportDetailView,
    ReportScheduleListCreateView, ReportScheduleDetailView,
    DashboardDetailView, DashboardListView,
    DashboardWidgetListCreateView, DashboardWidgetDetailView
)

urlpatterns = [
    # Report Generation Endpoints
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
    
    # Report CRUD Endpoints
    path('reports/', ReportListCreateView.as_view(), name='report-list-create'),
    path('reports/<int:pk>/', ReportDetailView.as_view(), name='report-detail'),
    
    # Report Schedule Endpoints
    path('report-schedules/', ReportScheduleListCreateView.as_view(), name='report-schedule-list-create'),
    path('report-schedules/<int:pk>/', ReportScheduleDetailView.as_view(), name='report-schedule-detail'),
    
    # Dashboard Endpoints
    path('dashboards/', DashboardListView.as_view(), name='dashboard-list'),
    path('dashboards/my/', DashboardDetailView.as_view(), name='dashboard-detail'),
    
    # Dashboard Widget Endpoints
    path('dashboards/<int:dashboard_id>/widgets/', DashboardWidgetListCreateView.as_view(), name='dashboard-widget-list-create'),
    path('widgets/<int:pk>/', DashboardWidgetDetailView.as_view(), name='dashboard-widget-detail'),
]