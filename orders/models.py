
from django.db import models
from accounts.models import Buyer
from products.models import Product

class Order(models.Model):
    STATUS_CHOICES = [
        ('placed', 'Order Placed'),
        ('accepted', 'Order Accepted'),
        ('shipped', 'Order Shipped'),
        ('delivered', 'Order Delivered'),
        ('cancelled', 'Order Cancelled'),
    ]
    buyer = models.ForeignKey(Buyer, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='placed')
    order_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order {self.id} by {self.buyer.user.username}"

class Review(models.Model):
    order = models.OneToOneField(Order, on_delete=models.CASCADE)
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])  # 1-5 stars
    comment = models.TextField(blank=True)
    review_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review for Order {self.order.id}"
