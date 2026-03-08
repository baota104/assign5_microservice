from django.db import models

class Order(models.Model):
    customer_id = models.IntegerField()
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    status = models.CharField(max_length=50, default='Pending') # Pending, Paid, Shipped
    created_at = models.DateTimeField(auto_now_add=True)

# THÊM BẢNG CHI TIẾT ĐƠN HÀNG
class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    book_id = models.IntegerField()
    quantity = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2) # Giá tại thời điểm chốt đơn