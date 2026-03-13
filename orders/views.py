
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from products.models import Product
from .models import Order
from .forms import OrderForm

@login_required
def place_order(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if not hasattr(request.user, 'buyer'):
        return redirect('home')
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            quantity = form.cleaned_data['quantity']
            if quantity > product.quantity:
                # handle error
                print("Error: Requested quantity exceeds available quantity")
                pass
            else:
                order = Order.objects.create(
                    buyer=request.user.buyer,
                    product=product,
                    quantity=quantity,
                    total_price=quantity * product.price
                )
                product.quantity -= quantity
                product.save()
                print(f"Order created: {order.id} for product {product.id}")
                return redirect('order_list')
        else:
            print("Order form errors:", form.errors)
    else:
        form = OrderForm()
    return render(request, 'place_order.html', {'form': form, 'product': product})

@login_required
def order_list(request):
    if hasattr(request.user, 'buyer'):
        orders = Order.objects.filter(buyer=request.user.buyer)
        print(f"Buyer {request.user.username} orders: {orders.count()}")
    elif hasattr(request.user, 'farmer'):
        orders = Order.objects.filter(product__farmer=request.user.farmer)
        print(f"Farmer {request.user.username} orders: {orders.count()}")
    else:
        orders = []
        print(f"User {request.user.username} has no orders (not buyer or farmer)")
    return render(request, 'order_list.html', {'orders': orders})

@login_required
def update_order_status(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    if not hasattr(request.user, 'farmer') or order.product.farmer != request.user.farmer:
        return redirect('home')
    if request.method == 'POST':
        status = request.POST.get('status')
        if status in ['accepted', 'shipped', 'delivered', 'cancelled']:
            order.status = status
            order.save()
            print(f"Order {order.id} status updated to {status} by farmer {request.user.username}")
    return redirect('farmer_dashboard')

@login_required
def add_review(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    if order.buyer != request.user.buyer or order.status != 'delivered':
        return redirect('home')
    if request.method == 'POST':
        rating = request.POST.get('rating')
        comment = request.POST.get('comment')
        from .models import Review
        Review.objects.create(order=order, rating=rating, comment=comment)
        return redirect('buyer_dashboard')
    return render(request, 'add_review.html', {'order': order})
