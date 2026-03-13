#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'farmer_marketplace.settings')
django.setup()

from django.test import Client
from django.contrib.auth.models import User
from accounts.models import Farmer, Buyer

def test_duplicate_registration():
    print("=== TESTING DUPLICATE REGISTRATION PREVENTION ===")
    
    # Get existing user data
    existing_user = User.objects.first()
    if not existing_user:
        print("No existing users found!")
        return
    
    print(f"Testing with existing username: {existing_user.username}")
    print(f"Testing with existing email: {existing_user.email}")
    
    client = Client()
    
    # Test duplicate username
    response = client.post('/accounts/farmer/register/', {
        'username': existing_user.username,
        'email': 'newemail@test.com',
        'password': 'password123',
        'password_confirm': 'password123',
        'phone': '1234567890',
        'location': 'Test City'
    })
    
    print(f"Duplicate username test - Status: {response.status_code}")
    if response.status_code == 200:
        content = response.content.decode()
        if 'already taken' in content:
            print("✅ Duplicate username properly prevented")
        else:
            print("❌ Duplicate username not detected")
    
    # Test duplicate email
    response = client.post('/accounts/farmer/register/', {
        'username': 'newusername123',
        'email': existing_user.email,
        'password': 'password123',
        'password_confirm': 'password123',
        'phone': '1234567890',
        'location': 'Test City'
    })
    
    print(f"Duplicate email test - Status: {response.status_code}")
    if response.status_code == 200:
        content = response.content.decode()
        if 'already registered' in content:
            print("✅ Duplicate email properly prevented")
        else:
            print("❌ Duplicate email not detected")
    
    # Test new valid registration
    response = client.post('/accounts/farmer/register/', {
        'username': 'newfarmer123',
        'email': 'newfarmer@test.com',
        'password': 'password123',
        'password_confirm': 'password123',
        'phone': '1234567890',
        'location': 'Test City'
    })
    
    print(f"New registration test - Status: {response.status_code}")
    if response.status_code == 302:  # Redirect on success
        print("✅ New registration successful")
    else:
        print("❌ New registration failed")

if __name__ == '__main__':
    test_duplicate_registration()
