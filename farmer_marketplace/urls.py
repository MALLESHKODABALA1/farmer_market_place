
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth.views import LogoutView
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('dashboard/farmer/', views.farmer_dashboard, name='farmer_dashboard'),
    path('dashboard/buyer/', views.buyer_dashboard, name='buyer_dashboard'),
    path('dashboard/admin/', views.admin_dashboard, name='admin_dashboard'),
    path('admin/add/farmer/', views.admin_add_farmer, name='admin_add_farmer'),
    path('admin/add/buyer/', views.admin_add_buyer, name='admin_add_buyer'),
    path('admin/delete/farmer/<int:farmer_id>/', views.admin_delete_farmer, name='admin_delete_farmer'),
    path('admin/delete/buyer/<int:buyer_id>/', views.admin_delete_buyer, name='admin_delete_buyer'),
    path('admin/delete/product/<int:product_id>/', views.admin_delete_product, name='admin_delete_product'),
    path('accounts/', include('accounts.urls')),
    path('products/', include('products.urls')),
    path('orders/', include('orders.urls')),
    path('logout/', LogoutView.as_view(), name='logout'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
