
from django.shortcuts import render, get_object_or_404, redirect
from .models import Product
from .forms import ProductForm
from django.contrib.auth.decorators import login_required

def product_list(request):
    products = Product.objects.all()
    return render(request, 'product_list.html', {'products': products})

@login_required
def add_product(request):
    if not hasattr(request.user, 'farmer'):
        return redirect('home')
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save(commit=False)
            product.farmer = request.user.farmer
            product.save()
            return redirect('product_list')
        else:
            # Debug: print form errors
            print("Form errors:", form.errors)
    else:
        form = ProductForm()
    return render(request, 'add_product.html', {'form': form})
