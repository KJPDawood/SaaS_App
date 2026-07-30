from django.contrib import admin
from .models import Payment, CashBook, GeneralLedger, ItemLedger


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('id', 'who_paid', 'client_vendor', 'amount', 'entry', 'method', 'date')
    search_fields = ('who_paid__username', 'client_vendor__username', 'description')
    list_filter = ('method', 'entry', 'date')


@admin.register(CashBook)
class CashBookAdmin(admin.ModelAdmin):
    list_display = ('id', 'reference', 'amount', 'entry', 'method', 'created_by', 'date')
    search_fields = ('reference', 'description', 'created_by__username')
    list_filter = ('entry', 'method', 'date')


@admin.register(GeneralLedger)
class GeneralLedgerAdmin(admin.ModelAdmin):
    list_display = ('id', 'account', 'amount', 'entry', 'created_by', 'date')
    search_fields = ('account', 'description', 'created_by__username')
    list_filter = ('entry', 'date')


@admin.register(ItemLedger)
class ItemLedgerAdmin(admin.ModelAdmin):
    list_display = ('id', 'item', 'stock_in', 'stock_out', 'recorded_by', 'date')
    search_fields = ('item__name', 'description', 'recorded_by__username')
    list_filter = ('date',)
