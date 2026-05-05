from django.db import models

class Item(models.Model):
    name = models.CharField(max_length=100)
    unit = models.CharField(max_length=20)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='items/', blank=True, null=True)
    stock = models.IntegerField(default=0)
    vendor = models.ForeignKey('user_management.User', on_delete=models.CASCADE, limit_choices_to={'role': 'vendor'})

    def __str__(self):
        return self.name
