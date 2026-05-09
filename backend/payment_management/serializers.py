from rest_framework import serializers
from .models import Payment, ItemLedger

class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = '__all__'

class ItemLedgerSerializer(serializers.ModelSerializer):
    class Meta:
        model = ItemLedger
        fields = '__all__'