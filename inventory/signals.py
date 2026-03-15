from django.db.models.signals import post_save
from django.dispatch import receiver
from purchase.models import GRN
from sales.models import Invoice
from .models import Stock, StockMovement

@receiver(post_save, sender=GRN)
def update_stock_on_grn(sender, instance, created, **kwargs):
    if instance.is_confirmed:
        # Check if already processed to avoid duplicate stock updates
        # For simplicity in this demo, we assume confirm only happens once
        po_items = instance.purchase_order.items.all()
        for item in po_items:
            stock, created_stock = Stock.objects.get_or_create(
                product=item.product,
                warehouse=instance.warehouse,
                defaults={'quantity': 0}
            )
            stock.quantity += item.quantity
            stock.save()
            
            # Record Movement
            StockMovement.objects.create(
                product=item.product,
                warehouse=instance.warehouse,
                quantity=item.quantity,
                movement_type='IN',
                reference=f"GRN #{instance.id}"
            )

@receiver(post_save, sender=Invoice)
def update_stock_on_invoice(sender, instance, created, **kwargs):
    if instance.is_confirmed and instance.warehouse:
        so_items = instance.sales_order.items.all()
        for item in so_items:
            try:
                stock = Stock.objects.get(
                    product=item.product,
                    warehouse=instance.warehouse
                )
                stock.quantity -= item.quantity
                stock.save()
                
                # Record Movement
                StockMovement.objects.create(
                    product=item.product,
                    warehouse=instance.warehouse,
                    quantity=item.quantity,
                    movement_type='OUT',
                    reference=f"INV #{instance.id}"
                )
            except Stock.DoesNotExist:
                # Handle error or create negative stock? 
                # Usually we should validate availability before confirming invoice
                pass
