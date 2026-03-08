from django.db import models 

class Cart(models.Model): 
    customer_id = models.IntegerField() # Lưu ID của khách từ customer-service

class CartItem(models.Model): 
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    book_id = models.IntegerField() # Lưu ID của sách từ book-service 
    quantity = models.IntegerField() 