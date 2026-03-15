from django.contrib import admin
from .models import Category, Product, Warehouse, Stock, StockMovement

admin.site.register(Category)
admin.site.register(Product)
admin.site.register(Warehouse)
admin.site.register(Stock)
admin.site.register(StockMovement)
