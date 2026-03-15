from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Product(models.Model):
    UOM_CHOICES = (
        ('UNIT', 'Unit'),
        ('KG', 'Kilogram'),
        ('LTR', 'Litre'),
        ('MTR', 'Metre'),
    )
    name = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    sku = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    uom = models.CharField(max_length=10, choices=UOM_CHOICES, default='UNIT')
    reorder_level = models.PositiveIntegerField(default=10)
    batch_tracking = models.BooleanField(default=False)

    def __str__(self):
        return self.name

class Warehouse(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=255)

    def __str__(self):
        return self.name

class Stock(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='stocks')
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, related_name='stocks')
    quantity = models.IntegerField(default=0)
    batch_number = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        unique_together = ('product', 'warehouse', 'batch_number')

    def __str__(self):
        return f"{self.product.name} in {self.warehouse.name} ({self.quantity})"

class StockMovement(models.Model):
    MOVEMENT_TYPES = (
        ('IN', 'Stock In'),
        ('OUT', 'Stock Out'),
    )
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    movement_type = models.CharField(max_length=10, choices=MOVEMENT_TYPES)
    reference = models.CharField(max_length=100, blank=True) # e.g. PO number or SO number
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.movement_type} - {self.product.name} ({self.quantity})"
