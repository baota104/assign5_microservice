# views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Staff
from .serializers import StaffSerializer
import requests

BOOK_SERVICE_URL = "http://book-service:8000"

class StaffListCreate(APIView):
    def get(self, request):
        staffs = Staff.objects.all()
        serializer = StaffSerializer(staffs, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = StaffSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

# Giả lập hành động "Staff manages books"
class StaffAddBook(APIView):
    def post(self, request):
        # Lấy thông tin sách từ request và đẩy sang book-service
        try:
            r = requests.post(f"{BOOK_SERVICE_URL}/books/", json=request.data)
            return Response(r.json(), status=r.status_code)
        except Exception as e:
            return Response({"error": "Cannot connect to Book Service"}, status=500)