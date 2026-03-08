from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Cart, CartItem
from .serializers import CartSerializer, CartItemSerializer
import requests

BOOK_SERVICE_URL = "http://book-service:8000"

# Hàm 1: Tạo giỏ hàng (Được gọi tự động từ customer-service)
class CartCreate(APIView):
    def post(self, request):
        serializer = CartSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

class AddCartItem(APIView):
    def get(self, request):
        items = CartItem.objects.all()
        serializer = CartItemSerializer(items, many=True)
        return Response(serializer.data)

    def post(self, request):
        cart_id = request.data.get("cart")
        book_id = request.data.get("book_id")
        quantity = int(request.data.get("quantity", 1))
        
        # 1. Kiểm tra sách có tồn tại ở book-service không
        try:
            r = requests.get(f"{BOOK_SERVICE_URL}/books/")
            books = r.json()
            if not any(b["id"] == int(book_id) for b in books):
                return Response({"error": "Book not found"}, status=404)
        except Exception as e:
            print("Lỗi kiểm tra sách:", e)
            
        # 2. KIỂM TRA TRÙNG LẶP VÀ CỘNG DỒN SỐ LƯỢNG
        existing_item = CartItem.objects.filter(cart_id=cart_id, book_id=book_id).first()
        if existing_item:
            existing_item.quantity += quantity
            existing_item.save()
            serializer = CartItemSerializer(existing_item)
            return Response(serializer.data)
            
        # 3. Nếu chưa có trong giỏ thì tạo mới
        serializer = CartItemSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
# Hàm 3: Xem toàn bộ đồ trong giỏ của một khách hàng
class ViewCart(APIView):
    def get(self, request, customer_id):
        try:
            cart = Cart.objects.get(customer_id=customer_id)
            items = CartItem.objects.filter(cart=cart)
            serializer = CartItemSerializer(items, many=True)
            return Response(serializer.data)
        except Cart.DoesNotExist:
            return Response({"error": "Cart not found"}, status=404)

# Hàm 4: Xóa 1 món đồ khỏi giỏ
class CartItemDetail(APIView):
    def delete(self, request, pk):
        try:
            item = CartItem.objects.get(pk=pk)
            item.delete()
            return Response({"message": "Xóa thành công!"}, status=204)
        except CartItem.DoesNotExist:
            return Response({"error": "Không tìm thấy item"}, status=404)