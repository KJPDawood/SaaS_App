from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import generics
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from akounto.permissions import IsAdmin
from django.db.models import Sum, Count
from django.utils import timezone
from datetime import timedelta
from sales_management.models import Sale, SaleItem
from purchase_management.models import Purchase, PurchaseItem
from payment_management.models import Payment
from item_management.models import Item
from user_management.models import User

from .models import Report, ReportSchedule, Dashboard, DashboardWidget, ReportMetadata
from .serializers import (
    ReportSerializer, ReportListSerializer, ReportScheduleSerializer,
    DashboardSerializer, DashboardDetailSerializer, DashboardWidgetSerializer
)

# ==================== REPORT GENERATION VIEWS ====================

class SalesReportView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]
    
    def get(self, request):
        total_sales = Sale.objects.aggregate(total=Sum('total'))['total'] or 0
        sales_count = Sale.objects.count()
        return Response({'total_sales': total_sales, 'sales_count': sales_count})

class PurchaseReportView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]
    
    def get(self, request):
        total_purchases = Purchase.objects.aggregate(total=Sum('total'))['total'] or 0
        purchase_count = Purchase.objects.count()
        return Response({'total_purchases': total_purchases, 'purchase_count': purchase_count})

class PaymentReportView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]
    
    def get(self, request):
        total_payments = Payment.objects.aggregate(total=Sum('amount'))['total'] or 0
        payment_count = Payment.objects.count()
        return Response({'total_payments': total_payments, 'payment_count': payment_count})

class MonthlySalesReportView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]
    
    def get(self, request):
        now = timezone.now()
        start_of_month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        monthly_sales = Sale.objects.filter(date__gte=start_of_month).aggregate(total=Sum('total'))['total'] or 0
        monthly_count = Sale.objects.filter(date__gte=start_of_month).count()
        return Response({'monthly_sales': monthly_sales, 'monthly_sales_count': monthly_count})

class MonthlyPurchasesReportView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]
    
    def get(self, request):
        now = timezone.now()
        start_of_month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        monthly_purchases = Purchase.objects.filter(date__gte=start_of_month).aggregate(total=Sum('total'))['total'] or 0
        monthly_count = Purchase.objects.filter(date__gte=start_of_month).count()
        return Response({'monthly_purchases': monthly_purchases, 'monthly_purchases_count': monthly_count})

class TopSellingItemsView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]
    
    def get(self, request):
        top_items = SaleItem.objects.values('item__name').annotate(total_quantity=Sum('quantity')).order_by('-total_quantity')[:10]
        return Response(list(top_items))

class VendorPerformanceView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]
    
    def get(self, request):
        vendors = User.objects.filter(role='vendor').annotate(total_sales=Sum('sales__total')).values('username', 'total_sales')
        return Response(list(vendors))

class ClientPurchasesView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]
    
    def get(self, request):
        clients = User.objects.filter(role='client').annotate(total_purchases=Sum('sales__total')).values('username', 'total_purchases')
        return Response(list(clients))

class InventoryReportView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]
    
    def get(self, request):
        items = Item.objects.values('name', 'stock', 'price')
        return Response(list(items))

class ProfitLossReportView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]
    
    def get(self, request):
        total_sales = Sale.objects.aggregate(total=Sum('total'))['total'] or 0
        total_purchases = Purchase.objects.aggregate(total=Sum('total'))['total'] or 0
        profit_loss = total_sales - total_purchases
        return Response({'total_sales': total_sales, 'total_purchases': total_purchases, 'profit_loss': profit_loss})


# ==================== REPORT MODEL CRUD ====================

class ReportListCreateView(generics.ListCreateAPIView):
    """List all reports or create a new one"""
    serializer_class = ReportListSerializer
    permission_classes = [IsAuthenticated, IsAdmin]
    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]
    search_fields = ['report_type', 'created_by__username']
    ordering_fields = ['created_at', 'report_type']
    ordering = ['-created_at']
    filterset_fields = ['report_type']
    
    def get_queryset(self):
        return Report.objects.all()
    
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class ReportDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Get, update, or delete a specific report"""
    serializer_class = ReportSerializer
    permission_classes = [IsAuthenticated, IsAdmin]
    
    def get_queryset(self):
        return Report.objects.all()


# ==================== REPORT SCHEDULE ====================

class ReportScheduleListCreateView(generics.ListCreateAPIView):
    """List all report schedules or create a new one"""
    serializer_class = ReportScheduleSerializer
    permission_classes = [IsAuthenticated, IsAdmin]
    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]
    search_fields = ['report_type']
    ordering_fields = ['created_at', 'report_type', 'frequency']
    ordering = ['-created_at']
    filterset_fields = ['report_type', 'frequency', 'is_active']
    
    def get_queryset(self):
        return ReportSchedule.objects.all()
    
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class ReportScheduleDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Get, update, or delete a specific report schedule"""
    serializer_class = ReportScheduleSerializer
    permission_classes = [IsAuthenticated, IsAdmin]
    
    def get_queryset(self):
        return ReportSchedule.objects.all()


# ==================== DASHBOARD ====================

class DashboardDetailView(generics.RetrieveUpdateAPIView):
    """Get or update user's dashboard"""
    serializer_class = DashboardDetailSerializer
    permission_classes = [IsAuthenticated]
    
    def get_object(self):
        obj, created = Dashboard.objects.get_or_create(user=self.request.user)
        return obj


class DashboardListView(generics.ListAPIView):
    """List public dashboards (admin only can see all)"""
    serializer_class = DashboardSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]
    search_fields = ['name', 'user__username']
    ordering_fields = ['created_at', 'name']
    ordering = ['-created_at']
    filterset_fields = ['is_public']
    
    def get_queryset(self):
        if self.request.user.role == 'admin':
            return Dashboard.objects.all()
        return Dashboard.objects.filter(is_public=True)


# ==================== DASHBOARD WIDGETS ====================

class DashboardWidgetListCreateView(generics.ListCreateAPIView):
    """List widgets for a dashboard or create a new one"""
    serializer_class = DashboardWidgetSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        dashboard_id = self.kwargs.get('dashboard_id')
        if self.request.user.role == 'admin':
            return DashboardWidget.objects.filter(dashboard_id=dashboard_id)
        return DashboardWidget.objects.filter(
            dashboard_id=dashboard_id,
            dashboard__user=self.request.user
        )
    
    def perform_create(self, serializer):
        dashboard = Dashboard.objects.get(id=self.kwargs.get('dashboard_id'))
        # Check permission
        if self.request.user.role != 'admin' and dashboard.user != self.request.user:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied()
        serializer.save(dashboard=dashboard)


class DashboardWidgetDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Get, update, or delete a dashboard widget"""
    serializer_class = DashboardWidgetSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        if self.request.user.role == 'admin':
            return DashboardWidget.objects.all()
        return DashboardWidget.objects.filter(dashboard__user=self.request.user)

