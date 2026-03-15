from django.shortcuts import render
from crm.models import Customer
from inventory.models import Product

def dashboard(request):
    context = {
        'customer_count': Customer.objects.count(),
        'product_count': Product.objects.count(),
    }
    return render(request, 'erp/dashboard.html', context)
