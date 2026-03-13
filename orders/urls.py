
from django.urls import path
from . import views

urlpatterns = [
    path('place/<int:product_id>/', views.place_order, name='place_order'),
    path('list/', views.order_list, name='order_list'),
    path('update/<int:order_id>/', views.update_order_status, name='update_order_status'),
    path('review/<int:order_id>/', views.add_review, name='add_review'),
]
