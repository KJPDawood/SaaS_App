from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum, Count
from django.utils import timezone
from datetime import timedelta
from sales_management.models import Sale, SaleItem
from purchase_management.models import Purchase, PurchaseItem
from payment_management.models import Payment
from item_management.models import Item
from user_management.models import User

class SalesReportView(APIView):
    def get(self, request):
        total_sales = Sale.objects.aggregate(total=Sum('total'))['total'] or 0
        sales_count = Sale.objects.count()
        return Response({'total_sales': total_sales, 'sales_count': sales_count})

class PurchaseReportView(APIView):
    def get(self, request):
        total_purchases = Purchase.objects.aggregate(total=Sum('total'))['total'] or 0
        purchase_count = Purchase.objects.count()
        return Response({'total_purchases': total_purchases, 'purchase_count': purchase_count})

class PaymentReportView(APIView):
    def get(self, request):
        total_payments = Payment.objects.aggregate(total=Sum('amount'))['total'] or 0
        payment_count = Payment.objects.count()
        return Response({'total_payments': total_payments, 'payment_count': payment_count})

class MonthlySalesReportView(APIView):
    def get(self, request):
        now = timezone.now()
        start_of_month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        monthly_sales = Sale.objects.filter(date__gte=start_of_month).aggregate(total=Sum('total'))['total'] or 0
        monthly_count = Sale.objects.filter(date__gte=start_of_month).count()
        return Response({'monthly_sales': monthly_sales, 'monthly_sales_count': monthly_count})

class MonthlyPurchasesReportView(APIView):
    def get(self, request):
        now = timezone.now()
        start_of_month = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        monthly_purchases = Purchase.objects.filter(date__gte=start_of_month).aggregate(total=Sum('total'))['total'] or 0
        monthly_count = Purchase.objects.filter(date__gte=start_of_month).count()
        return Response({'monthly_purchases': monthly_purchases, 'monthly_purchases_count': monthly_count})

class TopSellingItemsView(APIView):
    def get(self, request):
        top_items = SaleItem.objects.values('item__name').annotate(total_quantity=Sum('quantity')).order_by('-total_quantity')[:10]
        return Response(list(top_items))

class VendorPerformanceView(APIView):
    def get(self, request):
        vendors = User.objects.filter(role='vendor').annotate(total_sales=Sum('sales__total')).values('username', 'total_sales')
        return Response(list(vendors))

class ClientPurchasesView(APIView):
    def get(self, request):
        clients = User.objects.filter(role='client').annotate(total_purchases=Sum('sales__total')).values('username', 'total_purchases')
        return Response(list(clients))

class InventoryReportView(APIView):
    def get(self, request):
        items = Item.objects.values('name', 'stock', 'price')
        return Response(list(items))

class ProfitLossReportView(APIView):
    def get(self, request):
        total_sales = Sale.objects.aggregate(total=Sum('total'))['total'] or 0
        total_purchases = Purchase.objects.aggregate(total=Sum('total'))['total'] or 0
        profit_loss = total_sales - total_purchases
        return Response({'total_sales': total_sales, 'total_purchases': total_purchases, 'profit_loss': profit_loss})
