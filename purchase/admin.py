from django.contrib import admin
from .models import Vendor, PurchaseOrder, PurchaseOrderItem, GRN, PurchaseInvoice

admin.site.register(Vendor)
admin.site.register(PurchaseOrder)
admin.site.register(PurchaseOrderItem)
admin.site.register(GRN)
admin.site.register(PurchaseInvoice)
