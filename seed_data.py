import os
import django
import random
from datetime import date, timedelta

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'corporate_project.settings')
django.setup()

from assets.models import Asset, MaintenanceLog
from django.contrib.auth.models import User

def run_seed():
    # 1. Ensure an admin user exists
    admin_user, created = User.objects.get_or_create(username='admin')
    if created:
        admin_user.set_password('admin123')
        admin_user.is_staff = True
        admin_user.is_superuser = True
        admin_user.save()

    # 2. Create 15 Sample Assets
    asset_types = ['Laptop', 'Monitor', 'Phone', 'Furniture', 'Server']
    asset_names = [
        'ASUS 2026', 'N-Vision 2025', 'ACER 2000', 'Iphone 13 Pro', 'LazyBoy',
        'MacBook M3', 'Dell UltraSharp', 'Samsung S24', 'ErgoChair', 'HP ProLiant',
        'Logitech MX', 'ThinkPad X1', 'iPad Air', 'Standing Desk', 'Cisco Router'
    ]

    print("Creating assets...")
    for i in range(15):
        Asset.objects.get_or_create(
            name=asset_names[i],
            asset_type=random.choice(asset_types),
            cost=random.randint(500, 5000),
            assigned_to=admin_user if i % 2 == 0 else None # Some assigned, some not
        )

    # 3. Create 5 Maintenance Logs
    all_assets = Asset.objects.all()
    print("Creating maintenance logs...")
    for i in range(5):
        MaintenanceLog.objects.create(
            asset=all_assets[i],
            service_date=date.today() - timedelta(days=random.randint(1, 100)),
            description=f"Routine checkup and cleaning for {all_assets[i].name}.",
            cost=random.randint(50, 500)
        )

    print("Seeding complete! 15 Assets and 5 Logs created.")

if __name__ == "__main__":
    run_seed()