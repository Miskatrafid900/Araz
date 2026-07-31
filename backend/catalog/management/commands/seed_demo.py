from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.db import transaction

from catalog.models import Category, Product
from vendors.models import VendorProfile

User = get_user_model()

CATEGORIES = ['Lighting', 'Furniture', 'Home Decor', 'Kitchen', 'Textiles']

VENDORS = [
    {
        'email': 'lumen@demo.com',
        'business_name': 'Lumen BD',
        'first_name': 'Nadia',
        'return_policy': '7-day return on unused items in original packaging.',
        'shipping_rate': Decimal('60'),
        'products': [
            ('Arc floor lamp', 'Lighting', '4200', 8, 'Warm ambient arc lamp with marble base.'),
            ('Brass desk lamp', 'Lighting', '2600', 15, 'Adjustable brass task lamp.'),
            ('Paper pendant light', 'Lighting', '1800', 20, 'Handmade rice-paper pendant shade.'),
            ('Wall sconce, matte', 'Lighting', '1500', 12, 'Minimal up-down wall sconce.'),
        ],
    },
    {
        'email': 'oakline@demo.com',
        'business_name': 'Oakline Studio',
        'first_name': 'Tanvir',
        'return_policy': 'Exchange within 14 days for manufacturing defects.',
        'shipping_rate': Decimal('120'),
        'products': [
            ('Oak side table', 'Furniture', '5600', 6, 'Solid oak side table, oil finish.'),
            ('Rattan lounge chair', 'Furniture', '9800', 3, 'Woven rattan chair with cushion.'),
            ('Linen throw blanket', 'Textiles', '2200', 25, 'Stonewashed pure linen throw.'),
            ('Ceramic vase set', 'Home Decor', '1900', 18, 'Set of three matte ceramic vases.'),
        ],
    },
]


class Command(BaseCommand):
    help = 'Seed demo categories, approved vendors, and products.'

    @transaction.atomic
    def handle(self, *args, **options):
        cats = {name: Category.objects.get_or_create(name=name)[0] for name in CATEGORIES}
        self.stdout.write(f'Categories: {len(cats)}')

        for v in VENDORS:
            user, _ = User.objects.get_or_create(
                email=v['email'],
                defaults={'role': User.Role.VENDOR, 'first_name': v['first_name']},
            )
            user.role = User.Role.VENDOR
            user.set_password('demo12345')
            user.save()

            profile, _ = VendorProfile.objects.get_or_create(
                user=user, defaults={'business_name': v['business_name']}
            )
            profile.business_name = v['business_name']
            profile.verification_status = VendorProfile.Verification.APPROVED
            profile.return_policy = v['return_policy']
            profile.shipping_rate = v['shipping_rate']
            profile.save()

            for name, cat, price, stock, desc in v['products']:
                Product.objects.get_or_create(
                    vendor=profile,
                    name=name,
                    defaults={
                        'category': cats[cat],
                        'price': Decimal(price),
                        'stock': stock,
                        'description': desc,
                    },
                )
            self.stdout.write(self.style.SUCCESS(
                f'Vendor {v["business_name"]}: {len(v["products"])} products'
            ))

        self.stdout.write(self.style.SUCCESS('Demo data ready. Vendor logins use password: demo12345'))
