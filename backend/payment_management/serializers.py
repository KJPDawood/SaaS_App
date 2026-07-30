from rest_framework import serializers
from .models import Payment, CashBook, GeneralLedger, ItemLedger

class PaymentSerializer(serializers.ModelSerializer):
    who_paid_name = serializers.CharField(source='who_paid.username', read_only=True)
    client_vendor_name = serializers.CharField(source='client_vendor.username', read_only=True)

    class Meta:
        model = Payment
        fields = '__all__'

    def validate(self, data):
        method = data.get('method')
        if method == 'cheque':
            errors = {}
            if not data.get('cheque_number'):
                errors['cheque_number'] = 'Cheque number is required for cheque payments.'
            if not data.get('bank_name'):
                errors['bank_name'] = 'Bank name is required for cheque payments.'
            if errors:
                raise serializers.ValidationError(errors)
        return data

class CashBookSerializer(serializers.ModelSerializer):
    class Meta:
        model = CashBook
        fields = '__all__'

class GeneralLedgerSerializer(serializers.ModelSerializer):
    class Meta:
        model = GeneralLedger
        fields = '__all__'

class ItemLedgerSerializer(serializers.ModelSerializer):
    class Meta:
        model = ItemLedger
        fields = '__all__'