import os
import django
import csv

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_project.settings')
django.setup()

from accounts.models import Product

count = 0  # ✅ ← ეს დაამატე

with open('MOCK_DATA.csv', newline='', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        Product.objects.create(
            name=row['name'],
            description=row['description'],
            price=int(row['price']),
            stock=int(row['stock'])
        )
        count += 1  # ახლა იმუშავებს
print(f"✅ Successfully imported {count} products!")