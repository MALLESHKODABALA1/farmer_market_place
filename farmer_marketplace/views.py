from django.shortcuts import render, redirect, get_object_or_404
from accounts.models import Farmer, Buyer
from products.models import Product
from orders.models import Order
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Sum

def home(request):
    return render(request, 'home.html')

def farmer_dashboard(request):
    if not hasattr(request.user, 'farmer'):
        return redirect('home')
    farmer = request.user.farmer
    products = farmer.product_set.all()
    orders = Order.objects.filter(product__farmer=farmer)
    total_revenue = orders.aggregate(Sum('total_price'))['total_price__sum'] or 0
    return render(request, 'farmer_dashboard.html', {
        'products': products,
        'orders': orders,
        'total_revenue': total_revenue
    })

def buyer_dashboard(request):
    if not hasattr(request.user, 'buyer'):
        return redirect('home')
    buyer = request.user.buyer
    orders = Order.objects.filter(buyer=buyer)
    total_spent = orders.aggregate(Sum('total_price'))['total_price__sum'] or 0
    delivered_orders = orders.filter(status='delivered').count()
    pending_orders = orders.exclude(status__in=['delivered', 'cancelled']).count()
    return render(request, 'buyer_dashboard.html', {
        'orders': orders,
        'total_spent': total_spent,
        'delivered_orders': delivered_orders,
        'pending_orders': pending_orders
    })

def admin_dashboard(request):
    if not request.user.is_superuser:
        return redirect('home')
    farmers = Farmer.objects.all()
    buyers = Buyer.objects.all()
    products = Product.objects.all()
    orders = Order.objects.all()
    total_revenue = orders.aggregate(Sum('total_price'))['total_price__sum'] or 0
    delivered_orders = orders.filter(status='delivered').count()
    pending_orders = orders.exclude(status__in=['delivered', 'cancelled']).count()
    cancelled_orders = orders.filter(status='cancelled').count()
    return render(request, 'admin_dashboard.html', {
        'farmers': farmers,
        'buyers': buyers,
        'products': products,
        'orders': orders,
        'total_revenue': total_revenue,
        'delivered_orders': delivered_orders,
        'pending_orders': pending_orders,
        'cancelled_orders': cancelled_orders
    })

def admin_add_farmer(request):
    if not request.user.is_superuser:
        return redirect('home')
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        phone = request.POST.get('phone')
        location = request.POST.get('location')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
        else:
            user = User.objects.create_user(username=username, email=email, password=password)
            Farmer.objects.create(user=user, phone=phone, location=location)
            messages.success(request, 'Farmer added successfully')
    return redirect('admin_dashboard')

def admin_add_buyer(request):
    if not request.user.is_superuser:
        return redirect('home')
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        phone = request.POST.get('phone')
        location = request.POST.get('location')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
        else:
            user = User.objects.create_user(username=username, email=email, password=password)
            Buyer.objects.create(user=user, phone=phone, location=location)
            messages.success(request, 'Buyer added successfully')
    return redirect('admin_dashboard')

def admin_delete_farmer(request, farmer_id):
    if not request.user.is_superuser:
        return redirect('home')
    farmer = get_object_or_404(Farmer, id=farmer_id)
    user = farmer.user
    farmer.delete()
    user.delete()
    messages.success(request, 'Farmer deleted successfully')
    return redirect('admin_dashboard')

def admin_delete_buyer(request, buyer_id):
    if not request.user.is_superuser:
        return redirect('home')
    buyer = get_object_or_404(Buyer, id=buyer_id)
    user = buyer.user
    buyer.delete()
    user.delete()
    messages.success(request, 'Buyer deleted successfully')
    return redirect('admin_dashboard')

def admin_delete_product(request, product_id):
    if not request.user.is_superuser:
        return redirect('home')
    product = get_object_or_404(Product, id=product_id)
    product.delete()
    messages.success(request, 'Product deleted successfully')
    return redirect('admin_dashboard')

def admin_delete_order(request, order_id):
    if not request.user.is_superuser:
        return redirect('home')
    # Admin can no longer delete orders - only farmers can manage order status
    messages.error(request, 'Order management is now handled by farmers only')
    return redirect('admin_dashboard')