from django.db import models

class Payment(models.Model):
    order_id = models.IntegerField(unique=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    method = models.CharField(max_length=50, default='Credit Card')
    status = models.CharField(max_length=50, default='Success') # Tạm thời giả lập luôn luôn thanh toán thành công
    transaction_date = models.DateTimeField(auto_now_add=True)