from rest_framework.views import APIView
from rest_framework.response import Response
import requests
import random

BOOK_SERVICE_URL = "http://book-service:8000"

class RecommendBooks(APIView):
    def get(self, request, customer_id):
        try:
            # AI giả lập: Lấy danh sách toàn bộ sách
            r = requests.get(f"{BOOK_SERVICE_URL}/books/")
            all_books = r.json()
            
            # Gợi ý ngẫu nhiên 3 cuốn sách
            if len(all_books) > 3:
                recommended = random.sample(all_books, 3)
            else:
                recommended = all_books
                
            return Response({
                "customer_id": customer_id,
                "recommended_books": recommended,
                "ai_message": "Dựa trên sở thích của bạn, chúng tôi gợi ý những cuốn sách này!"
            })
        except Exception as e:
            return Response({"error": "AI Service is currently unavailable"}, status=500)