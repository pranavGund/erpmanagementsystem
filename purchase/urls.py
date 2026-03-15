from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    VendorViewSet, PurchaseOrderViewSet, PurchaseOrderItemViewSet,
    GRNViewSet, PurchaseInvoiceViewSet
)

router = DefaultRouter()
router.register(r'vendors', VendorViewSet)
router.register(r'orders', PurchaseOrderViewSet)
router.register(r'items', PurchaseOrderItemViewSet)
router.register(r'grn', GRNViewSet)
router.register(r'invoices', PurchaseInvoiceViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
