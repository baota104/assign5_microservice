from django.urls import path
from .views import ShippingCreate

urlpatterns = [
    path('shipping/', ShippingCreate.as_view()),
]