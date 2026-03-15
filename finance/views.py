from rest_framework import viewsets, views, response
from .models import Transaction, Payment, AccountLedger
from .serializers import TransactionSerializer, PaymentSerializer, AccountLedgerSerializer
from django.db.models import Sum

class TransactionViewSet(viewsets.ModelViewSet):
    queryset = Transaction.objects.all()
    serializer_class = TransactionSerializer

class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer

class AccountLedgerViewSet(viewsets.ModelViewSet):
    queryset = AccountLedger.objects.all()
    serializer_class = AccountLedgerSerializer

class ProfitLossView(views.APIView):
    def get(self, request):
        income = Transaction.objects.filter(transaction_type='INCOME').aggregate(total=Sum('amount'))['total'] or 0
        expense = Transaction.objects.filter(transaction_type='EXPENSE').aggregate(total=Sum('amount'))['total'] or 0
        return response.Response({
            'total_income': income,
            'total_expense': expense,
            'net_profit': income - expense
        })
