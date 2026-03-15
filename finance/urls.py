from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TransactionViewSet, PaymentViewSet, AccountLedgerViewSet, ProfitLossView

router = DefaultRouter()
router.register(r'transactions', TransactionViewSet)
router.register(r'payments', PaymentViewSet)
router.register(r'ledger', AccountLedgerViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('profit-loss/', ProfitLossView.as_view(), name='profit-loss'),
]
