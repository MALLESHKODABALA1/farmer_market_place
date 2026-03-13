
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib import messages
from .forms import FarmerRegistrationForm, BuyerRegistrationForm
from .models import Farmer, Buyer
from django.contrib.auth.models import User

def farmer_register(request):
    if request.method == 'POST':
        form = FarmerRegistrationForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            
            # Check if username already exists
            if User.objects.filter(username=username).exists():
                messages.error(request, f'Username "{username}" is already taken. Please choose a different username.')
                return render(request, 'register.html', {'form': form, 'role': 'farmer'})
            
            # Check if email already exists
            if User.objects.filter(email=email).exists():
                messages.error(request, f'Email "{email}" is already registered. Please use a different email.')
                return render(request, 'register.html', {'form': form, 'role': 'farmer'})
            
            try:
                user = User.objects.create_user(username=username, email=email, password=password)
                farmer = form.save(commit=False)
                farmer.user = user
                farmer.save()
                login(request, user)
                messages.success(request, f'Welcome {username}! Your farmer account has been created successfully.')
                return redirect('home')
            except Exception as e:
                messages.error(request, f'Error creating account: {str(e)}')
                return render(request, 'register.html', {'form': form, 'role': 'farmer'})
    else:
        form = FarmerRegistrationForm()
    return render(request, 'register.html', {'form': form, 'role': 'farmer'})

def buyer_register(request):
    if request.method == 'POST':
        form = BuyerRegistrationForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            
            # Check if username already exists
            if User.objects.filter(username=username).exists():
                messages.error(request, f'Username "{username}" is already taken. Please choose a different username.')
                return render(request, 'register.html', {'form': form, 'role': 'buyer'})
            
            # Check if email already exists
            if User.objects.filter(email=email).exists():
                messages.error(request, f'Email "{email}" is already registered. Please use a different email.')
                return render(request, 'register.html', {'form': form, 'role': 'buyer'})
            
            try:
                user = User.objects.create_user(username=username, email=email, password=password)
                buyer = form.save(commit=False)
                buyer.user = user
                buyer.save()
                login(request, user)
                messages.success(request, f'Welcome {username}! Your buyer account has been created successfully.')
                return redirect('home')
            except Exception as e:
                messages.error(request, f'Error creating account: {str(e)}')
                return render(request, 'register.html', {'form': form, 'role': 'buyer'})
    else:
        form = BuyerRegistrationForm()
    return render(request, 'register.html', {'form': form, 'role': 'buyer'})

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid credentials')
    return render(request, 'login.html')
