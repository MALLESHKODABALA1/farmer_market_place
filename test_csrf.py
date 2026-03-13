#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'farmer_marketplace.settings')
django.setup()

from django.test import Client
from django.contrib.auth.models import User
from products.models import Product

def test_csrf_order():
    print("=== TESTING CSRF ORDER CREATION ===")
    
    # Get a buyer user
    buyer_user = User.objects.filter(buyer__isnull=False).first()
    if not buyer_user:
        print("No buyer user found!")
        return
    
    # Get a product
    product = Product.objects.first()
    if not product:
        print("No products found!")
        return
    
    print(f"Testing with buyer: {buyer_user.username}, product: {product.get_crop_type_display()}")
    
    # Create client and login
    client = Client()
    client.login(username=buyer_user.username, password='password')
    
    # Test GET request first (to get CSRF token)
    response = client.get('/products/')
    print(f"GET /products/ status: {response.status_code}")
    
    # Test POST request with CSRF
    response = client.post(f'/orders/place/{product.id}/', {
        'quantity': 2,
    }, follow=True)
    
    print(f"POST /orders/place/{product.id}/ status: {response.status_code}")
    
    if response.status_code == 200:
        print("✅ Order placed successfully!")
        print("Redirected to:", response.redirect_chain[-1][0] if response.redirect_chain else "Unknown")
    elif response.status_code == 403:
        print("❌ CSRF error detected")
        print("Response content:", response.content.decode()[:200])
    else:
        print(f"❌ Unexpected status: {response.status_code}")
        print("Response content:", response.content.decode()[:200])

if __name__ == '__main__':
    test_csrf_order()
