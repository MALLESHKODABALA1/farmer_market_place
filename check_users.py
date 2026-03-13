#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'farmer_marketplace.settings')
django.setup()

from django.contrib.auth.models import User

for user in User.objects.all():
    print(f'User: {user.username}, Is Buyer: {hasattr(user, "buyer")}, Is Farmer: {hasattr(user, "farmer")}')
