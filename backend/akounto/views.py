from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from user_management.models import User
from item_management.models import Item
from sales_management.models import Sale
from purchase_management.models import Purchase

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if user.role == 'admin':
                return redirect('admin_dashboard')
            elif user.role == 'vendor':
                return redirect('vendor_dashboard')
            else:
                messages.error(request, 'Access denied.')
        else:
            messages.error(request, 'Invalid credentials.')
    return render(request, 'login.html')

@login_required
def admin_dashboard(request):
    if request.user.role != 'admin':
        return redirect('login')
    total_vendors = User.objects.filter(role='vendor').count()
    total_clients = User.objects.filter(role='client').count()
    active_users = User.objects.filter(is_blocked=False).count()
    total_revenue = Sale.objects.aggregate(total=models.Sum('total'))['total'] or 0
    vendors = User.objects.filter(role='vendor')
    return render(request, 'admin_dashboard.html', {
        'total_vendors': total_vendors,
        'total_clients': total_clients,
        'active_users': active_users,
        'total_revenue': total_revenue,
        'vendors': vendors,
    })

@login_required
def vendor_dashboard(request):
    if request.user.role != 'vendor':
        return redirect('login')
    items = Item.objects.filter(vendor=request.user)
    total_sales = Sale.objects.filter(vendor=request.user).aggregate(total=models.Sum('total'))['total'] or 0
    total_purchases = Purchase.objects.filter(vendor=request.user).aggregate(total=models.Sum('total'))['total'] or 0
    profit = total_sales - total_purchases
    low_stock_count = items.filter(stock__lt=10).count()
    return render(request, 'vendor_dashboard.html', {
        'items': items,
        'total_sales': total_sales,
        'total_purchases': total_purchases,
        'profit': profit,
        'low_stock_count': low_stock_count,
    })

def logout_view(request):
    logout(request)
    return redirect('login')