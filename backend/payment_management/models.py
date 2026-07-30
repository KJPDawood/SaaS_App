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

    def create_ledger_entries(self, created_by):
        CashBook.objects.create(
            reference=f"Payment #{self.id}",
            amount=self.amount,
            entry=self.entry,
            method=self.method,
            description=self.description,
            payment=self,
            created_by=created_by,
        )
        GeneralLedger.objects.create(
            account=f"{self.method.title()} Account",
            amount=self.amount,
            entry=self.entry,
            description=self.description or f"Payment from {self.who_paid} to {self.client_vendor}",
            payment=self,
            created_by=created_by,
        )


class CashBook(models.Model):
    ENTRY_CHOICES = Payment.ENTRY_CHOICES
    PAYMENT_METHOD_CHOICES = Payment.PAYMENT_METHOD_CHOICES

    date = models.DateTimeField(auto_now_add=True)
    reference = models.CharField(max_length=100, blank=True)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    entry = models.CharField(max_length=6, choices=ENTRY_CHOICES)
    method = models.CharField(max_length=10, choices=PAYMENT_METHOD_CHOICES, blank=True)
    description = models.TextField(blank=True)
    payment = models.ForeignKey(Payment, null=True, blank=True, on_delete=models.SET_NULL, related_name='cashbook_entries')
    created_by = models.ForeignKey('user_management.User', on_delete=models.CASCADE, related_name='cashbook_entries')

    def __str__(self):
        return f"CashBook {self.id} - {self.amount}"


class GeneralLedger(models.Model):
    ENTRY_CHOICES = Payment.ENTRY_CHOICES

    date = models.DateTimeField(auto_now_add=True)
    account = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    entry = models.CharField(max_length=6, choices=ENTRY_CHOICES)
    description = models.TextField(blank=True)
    payment = models.ForeignKey(Payment, null=True, blank=True, on_delete=models.SET_NULL, related_name='general_ledger_entries')
    created_by = models.ForeignKey('user_management.User', on_delete=models.CASCADE, related_name='general_ledger_entries')

    def __str__(self):
        return f"GeneralLedger {self.id} - {self.account} - {self.amount}"


class ItemLedger(models.Model):
    item = models.ForeignKey('item_management.Item', on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)
    stock_in = models.IntegerField(default=0)
    stock_out = models.IntegerField(default=0)
    description = models.TextField(blank=True)
    recorded_by = models.ForeignKey('user_management.User', null=True, blank=True, on_delete=models.SET_NULL, related_name='item_ledger_entries')

    def __str__(self):
        return f"ItemLedger {self.id} - {self.item.name}"
