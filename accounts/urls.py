
from django.urls import path
from . import views

urlpatterns = [
    path('farmer/register/', views.farmer_register, name='farmer_register'),
    path('buyer/register/', views.buyer_register, name='buyer_register'),
    path('login/', views.login_view, name='login'),
]
