from django.db import models

class Shipping(models.Model):
    order_id = models.IntegerField(unique=True)
    address = models.CharField(max_length=500)
    shipping_status = models.CharField(max_length=50, default='Preparing') # Preparing, Delivering, Delivered