from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Shipping
from .serializers import ShippingSerializer

class ShippingCreate(APIView):
    def get(self, request):
        ships = Shipping.objects.all()
        serializer = ShippingSerializer(ships, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ShippingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)