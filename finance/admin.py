from django.contrib import admin
from .models import Transaction, Payment, AccountLedger

admin.site.register(Transaction)
admin.site.register(Payment)
admin.site.register(AccountLedger)
