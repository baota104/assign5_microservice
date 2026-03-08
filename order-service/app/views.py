from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Order, OrderItem
from .serializers import OrderSerializer
import requests

PAY_SERVICE_URL = "http://pay-service:8000"
SHIP_SERVICE_URL = "http://ship-service:8000"

class OrderListCreate(APIView):
    def get(self, request):
        orders = Order.objects.all()
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data)

    def post(self, request):
        # 1. Lấy dữ liệu từ request
        customer_id = request.data.get('customer_id')
        items_data = request.data.get('items', []) # Mảng các món hàng truyền vào
        
        if not items_data:
            return Response({"error": "Order must have at least one item"}, status=400)

        # 2. Tính tổng tiền và tạo Order
        total_amount = sum(float(item['price']) * int(item['quantity']) for item in items_data)
        order = Order.objects.create(
            customer_id=customer_id,
            total_amount=total_amount
        )

        # 3. Tạo các OrderItem
        for item in items_data:
            OrderItem.objects.create(
                order=order,
                book_id=item['book_id'],
                quantity=item['quantity'],
                price=item['price']
            )
        try:
            # Gọi thanh toán
            requests.post(
                f"{PAY_SERVICE_URL}/payments/",
                json={"order_id": order.id, "amount": str(total_amount), "method": "Credit Card"}
            )
            # Gọi giao hàng
            requests.post(
                f"{SHIP_SERVICE_URL}/shipping/",
                json={"order_id": order.id, "address": request.data.get("address", "Hà Nội")}
            )
        except Exception as e:
            pass # Bỏ qua nếu các service con chưa chạy kịp    

        # # 4. Tự động gọi Ship Service
        # try:
        #     requests.post(
        #         f"{SHIP_SERVICE_URL}/shipping/",
        #         json={"order_id": order.id, "address": request.data.get("address", "Hà Nội")}
        #     )
        # except Exception as e:
        #     pass # Bỏ qua nếu ship-service chưa chạy

        # Trả về kết quả JSON đã bao gồm cả items
        serializer = OrderSerializer(order)
        return Response(serializer.data)