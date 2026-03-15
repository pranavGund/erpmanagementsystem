import os
import django
import datetime

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'erp_backend.settings')
django.setup()

from django.contrib.auth import get_user_model
from hr.models import Department, Employee
from inventory.models import Category, Product, Warehouse
from crm.models import Customer
from purchase.models import Vendor

User = get_user_model()

def seed():
    # 1. Create Admin User
    if not User.objects.filter(username='admin').exists():
        admin = User.objects.create_superuser('admin', 'admin@erp.local', 'admin123')
        print("Admin user created.")
    else:
        admin = User.objects.get(username='admin')

    # 2. HR Data
    dept, _ = Department.objects.get_or_create(name='Sales', description='Sales Department')
    Employee.objects.get_or_create(
        user=admin,
        department=dept,
        designation='System Admin',
        salary=50000,
        joining_date=datetime.date.today()
    )

    # 3. Inventory Data
    cat, _ = Category.objects.get_or_create(name='Electronics')
    prod, _ = Product.objects.get_or_create(
        name='Laptop',
        category=cat,
        sku='LAP001',
        price=1000,
        reorder_level=5
    )
    wh, _ = Warehouse.objects.get_or_create(name='Main Warehouse', location='Downtown')

    # 4. CRM Data
    Customer.objects.get_or_create(
        name='John Doe',
        email='john@example.com',
        phone='1234567890',
        status='ACTIVE'
    )

    # 5. Purchase Data
    Vendor.objects.get_or_create(
        name='Tech Supplies Inc',
        email='sales@techsupplies.com',
        phone='0987654321'
    )

    print("Sample data seeded successfully.")

if __name__ == '__main__':
    seed()
