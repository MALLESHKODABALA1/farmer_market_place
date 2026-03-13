
from django.db import models
from accounts.models import Farmer

class Product(models.Model):
    CROP_CHOICES = [
        ('rice', 'Rice'),
        ('wheat', 'Wheat'),
        ('corn', 'Corn'),
        ('tomato', 'Tomato'),
        ('potato', 'Potato'),
        ('onion', 'Onion'),
        ('carrot', 'Carrot'),
        ('cabbage', 'Cabbage'),
        ('spinach', 'Spinach'),
        ('lettuce', 'Lettuce'),
        ('broccoli', 'Broccoli'),
        ('cauliflower', 'Cauliflower'),
        ('peas', 'Peas'),
        ('beans', 'Beans'),
        ('eggplant', 'Eggplant'),
        ('cucumber', 'Cucumber'),
        ('pepper', 'Bell Pepper'),
        ('garlic', 'Garlic'),
        ('ginger', 'Ginger'),
        ('mango', 'Mango'),
        ('banana', 'Banana'),
        ('apple', 'Apple'),
        ('orange', 'Orange'),
        ('grapes', 'Grapes'),
        ('strawberry', 'Strawberry'),
    ]

    farmer = models.ForeignKey(Farmer, on_delete=models.CASCADE)
    crop_type = models.CharField(max_length=20, choices=CROP_CHOICES, default='rice')
    quantity = models.IntegerField()  # in kg
    price = models.DecimalField(max_digits=10, decimal_places=2)  # per kg
    harvest_date = models.DateField()
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.get_crop_type_display()} by {self.farmer.user.username}"

    def get_crop_image(self):
        """Return the image path for the selected crop"""
        crop_images = {
            'rice': 'crops/rice.jpg',
            'wheat': 'crops/wheat.jpg',
            'corn': 'crops/corn.jpg',
            'tomato': 'crops/tomato.jpg',
            'potato': 'crops/potato.jpg',
            'onion': 'crops/onion.jpg',
            'carrot': 'crops/carrot.jpg',
            'cabbage': 'crops/cabbage.jpg',
            'spinach': 'crops/spinach.jpg',
            'lettuce': 'crops/lettuce.jpg',
            'broccoli': 'crops/broccoli.jpg',
            'cauliflower': 'crops/cauliflower.jpg',
            'peas': 'crops/peas.jpg',
            'beans': 'crops/beans.jpg',
            'eggplant': 'crops/eggplant.jpg',
            'cucumber': 'crops/cucumber.jpg',
            'pepper': 'crops/pepper.jpg',
            'garlic': 'crops/garlic.jpg',
            'ginger': 'crops/ginger.jpg',
            'mango': 'crops/mango.jpg',
            'banana': 'crops/banana.jpg',
            'apple': 'crops/apple.jpg',
            'orange': 'crops/orange.jpg',
            'grapes': 'crops/grapes.jpg',
            'strawberry': 'crops/strawberry.jpg',
        }
        return crop_images.get(self.crop_type, 'crops/default.jpg')
