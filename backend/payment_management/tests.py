from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Payment, CashBook, GeneralLedger
from .serializers import PaymentSerializer


class PaymentManagementTests(TestCase):
    def setUp(self):
        self.User = get_user_model()
        self.client_user = self.User.objects.create_user(
            username='client_user',
            password='testpass',
            role='client'
        )
        self.vendor_user = self.User.objects.create_user(
            username='vendor_user',
            password='testpass',
            role='vendor'
        )
        self.admin_user = self.User.objects.create_user(
            username='admin_user',
            password='testpass',
            role='admin'
        )

    def test_cheque_payment_requires_cheque_fields(self):
        data = {
            'who_paid': self.client_user.id,
            'client_vendor': self.vendor_user.id,
            'amount': '150.00',
            'method': 'cheque',
            'entry': 'debit',
            'description': 'Test cheque payment',
        }
        serializer = PaymentSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('cheque_number', serializer.errors)
        self.assertIn('bank_name', serializer.errors)

    def test_payment_create_generates_ledger_entries(self):
        payment = Payment.objects.create(
            who_paid=self.client_user,
            client_vendor=self.vendor_user,
            amount='200.00',
            method='cash',
            entry='debit',
            description='Test cash payment',
        )
        payment.create_ledger_entries(created_by=self.admin_user)

        self.assertTrue(CashBook.objects.filter(payment=payment).exists())
        self.assertTrue(GeneralLedger.objects.filter(payment=payment).exists())

        cashbook_entry = CashBook.objects.get(payment=payment)
        ledger_entry = GeneralLedger.objects.get(payment=payment)

        self.assertEqual(str(cashbook_entry.reference), f'Payment #{payment.id}')
        self.assertEqual(ledger_entry.account, 'Cash Account')
