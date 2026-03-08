from django.urls import path
from .views import ReviewListCreate

urlpatterns = [
    path('reviews/', ReviewListCreate.as_view()), # Dùng để POST
    path('reviews/<int:book_id>/', ReviewListCreate.as_view()), # Dùng để GET
]