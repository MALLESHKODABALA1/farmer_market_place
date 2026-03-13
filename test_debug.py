#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'farmer_marketplace.settings')
django.setup()

from django.contrib.auth.models import User
from accounts.models import Farmer, Buyer
from products.models import Product
from orders.models import Order

print("=== DEBUGGING FARMER MARKETPLACE ===")
print(f"Total Users: {User.objects.count()}")
print(f"Total Farmers: {Farmer.objects.count()}")
print(f"Total Buyers: {Buyer.objects.count()}")
print(f"Total Products: {Product.objects.count()}")
print(f"Total Orders: {Order.objects.count()}")

print("\n=== USERS ===")
for user in User.objects.all():
    print(f"User: {user.username}")
    if hasattr(user, 'farmer'):
        print(f"  - Farmer: {user.farmer.phone}, {user.farmer.location}")
    if hasattr(user, 'buyer'):
        print(f"  - Buyer: {user.buyer.phone}, {user.buyer.location}")

print("\n=== PRODUCTS ===")
for product in Product.objects.all():
    print(f"Product {product.id}: {product.get_crop_type_display()} by {product.farmer.user.username}")
    print(f"  - Quantity: {product.quantity} kg, Price: ₹{product.price}/kg")

print("\n=== ORDERS ===")
for order in Order.objects.all():
    print(f"Order {order.id}: {order.product.get_crop_type_display()} - {order.quantity}kg")
    print(f"  - Buyer: {order.buyer.user.username}")
    print(f"  - Farmer: {order.product.farmer.user.username}")
    print(f"  - Status: {order.status}, Total: ₹{order.total_price}")

print("\n=== TESTING ORDER FILTERING ===")
for farmer in Farmer.objects.all():
    farmer_orders = Order.objects.filter(product__farmer=farmer)
    print(f"Farmer {farmer.user.username} has {farmer_orders.count()} orders:")
    for order in farmer_orders:
        print(f"  - Order {order.id}: {order.product.get_crop_type_display()} by {order.buyer.user.username}")

for buyer in Buyer.objects.all():
    buyer_orders = Order.objects.filter(buyer=buyer)
    print(f"Buyer {buyer.user.username} has {buyer_orders.count()} orders:")
    for order in buyer_orders:
        print(f"  - Order {order.id}: {order.product.get_crop_type_display()} from {order.product.farmer.user.username}")
