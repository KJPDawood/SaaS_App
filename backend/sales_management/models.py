from django.db import models

class Sale(models.Model):
    bill_number = models.CharField(max_length=20, unique=True)
    client = models.ForeignKey('user_management.User', on_delete=models.CASCADE, limit_choices_to={'role': 'client'})
    vendor = models.ForeignKey('user_management.User', on_delete=models.CASCADE, related_name='sales', limit_choices_to={'role': 'vendor'})
    total = models.DecimalField(max_digits=10, decimal_places=2)
    discount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Sale {self.bill_number}"

class SaleItem(models.Model):
    sale = models.ForeignKey(Sale, on_delete=models.CASCADE)
    item = models.ForeignKey('item_management.Item', on_delete=models.CASCADE)
    quantity = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.item.name} x {self.quantity}"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.item.stock -= self.quantity
        self.item.save()
