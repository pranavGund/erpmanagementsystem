from rest_framework import viewsets
from .models import Vendor, PurchaseOrder, PurchaseOrderItem, GRN, PurchaseInvoice
from .serializers import (
    VendorSerializer, PurchaseOrderSerializer, PurchaseOrderItemSerializer,
    GRNSerializer, PurchaseInvoiceSerializer
)

class VendorViewSet(viewsets.ModelViewSet):
    queryset = Vendor.objects.all()
    serializer_class = VendorSerializer

class PurchaseOrderViewSet(viewsets.ModelViewSet):
    queryset = PurchaseOrder.objects.all()
    serializer_class = PurchaseOrderSerializer

class PurchaseOrderItemViewSet(viewsets.ModelViewSet):
    queryset = PurchaseOrderItem.objects.all()
    serializer_class = PurchaseOrderItemSerializer

class GRNViewSet(viewsets.ModelViewSet):
    queryset = GRN.objects.all()
    serializer_class = GRNSerializer

class PurchaseInvoiceViewSet(viewsets.ModelViewSet):
    queryset = PurchaseInvoice.objects.all()
    serializer_class = PurchaseInvoiceSerializer
