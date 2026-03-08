from rest_framework import serializers
from .models import Order, OrderItem

class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrderItem
        fields = '__all__'

class OrderSerializer(serializers.ModelSerializer):
    # Lấy luôn danh sách chi tiết đơn hàng đính kèm vào JSON
    items = OrderItemSerializer(many=True, read_only=True) 
    
    class Meta:
        model = Order
        fields = '__all__'