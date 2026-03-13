#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'farmer_marketplace.settings')
django.setup()

from django.contrib.auth.models import User
from accounts.models import Farmer, Buyer
from products.models import Product
from orders.models import Order
from products.forms import ProductForm
from orders.forms import OrderForm
from django.test import RequestFactory
from django.contrib.sessions.middleware import SessionMiddleware
from django.contrib.messages.middleware import MessageMiddleware

def test_product_creation():
    print("=== TESTING PRODUCT CREATION ===")
    
    # Get a farmer user
    farmer_user = User.objects.filter(farmer__isnull=False).first()
    if not farmer_user:
        print("No farmer user found!")
        return
    
    print(f"Testing with farmer: {farmer_user.username}")
    
    # Create a mock request
    factory = RequestFactory()
    request = factory.post('/products/add/', {
        'crop_type': 'tomato',
        'quantity': 100,
        'price': 40.50,
        'harvest_date': '2024-12-15',
        'description': 'Fresh organic tomatoes'
    })
    
    # Add user to request
    request.user = farmer_user
    
    # Add middleware
    middleware = SessionMiddleware(lambda x: None)
    middleware.process_request(request)
    request.session.save()
    
    messages = MessageMiddleware(lambda x: None)
    messages.process_request(request)
    
    # Test the form
    form = ProductForm(request.POST)
    if form.is_valid():
        product = form.save(commit=False)
        product.farmer = farmer_user.farmer
        product.save()
        print(f"✅ Product created successfully: {product.get_crop_type_display()}")
        return product
    else:
        print(f"❌ Form errors: {form.errors}")
        return None

def test_order_creation():
    print("\n=== TESTING ORDER CREATION ===")
    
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
    
    # Create a mock request
    factory = RequestFactory()
    request = factory.post(f'/orders/place/{product.id}/', {
        'quantity': 5
    })
    
    # Add user to request
    request.user = buyer_user
    
    # Add middleware
    middleware = SessionMiddleware(lambda x: None)
    middleware.process_request(request)
    request.session.save()
    
    messages = MessageMiddleware(lambda x: None)
    messages.process_request(request)
    
    # Test the form
    form = OrderForm(request.POST)
    if form.is_valid():
        quantity = form.cleaned_data['quantity']
        if quantity <= product.quantity:
            order = Order.objects.create(
                buyer=buyer_user.buyer,
                product=product,
                quantity=quantity,
                total_price=quantity * product.price
            )
            product.quantity -= quantity
            product.save()
            print(f"✅ Order created successfully: {order.id}")
            return order
        else:
            print(f"❌ Quantity {quantity} exceeds available {product.quantity}")
            return None
    else:
        print(f"❌ Form errors: {form.errors}")
        return None

def test_farmer_order_visibility():
    print("\n=== TESTING FARMER ORDER VISIBILITY ===")
    
    # Test each farmer
    for farmer in Farmer.objects.all():
        orders = Order.objects.filter(product__farmer=farmer)
        print(f"Farmer {farmer.user.username} should see {orders.count()} orders:")
        for order in orders:
            print(f"  - Order {order.id}: {order.product.get_crop_type_display()} by {order.buyer.user.username}")

if __name__ == '__main__':
    print("Testing Farmer Marketplace Functionality")
    print("=" * 50)
    
    # Test product creation
    product = test_product_creation()
    
    # Test order creation
    order = test_order_creation()
    
    # Test farmer order visibility
    test_farmer_order_visibility()
    
    print("\n" + "=" * 50)
    print("Test completed!")
