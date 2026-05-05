from django.db import models

class Payment(models.Model):
    PAYMENT_METHOD_CHOICES = (
        ('cash', 'Cash'),
        ('online', 'Online'),
        ('cheque', 'Cheque'),
    )
    ENTRY_CHOICES = (
        ('debit', 'Debit'),
        ('credit', 'Credit'),
    )
    who_paid = models.ForeignKey('user_management.User', on_delete=models.CASCADE, related_name='payments_made')
    client_vendor = models.ForeignKey('user_management.User', on_delete=models.CASCADE, related_name='payments_received')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    method = models.CharField(max_length=10, choices=PAYMENT_METHOD_CHOICES)
    entry = models.CharField(max_length=6, choices=ENTRY_CHOICES)
    date = models.DateTimeField(auto_now_add=True)
    description = models.TextField(blank=True)
    cheque_number = models.CharField(max_length=50, blank=True)
    bank_name = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"Payment {self.id} - {self.amount}"

class CashBook(models.Model):
    # Similar to Payment, perhaps use Payment for cash book
    pass

class GeneralLedger(models.Model):
    # Perhaps a view or separate entries
    pass

class ItemLedger(models.Model):
    item = models.ForeignKey('item_management.Item', on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)
    stock_in = models.IntegerField(default=0)
    stock_out = models.IntegerField(default=0)
    description = models.TextField(blank=True)
