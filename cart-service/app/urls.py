from django.urls import path
# NHỚ PHẢI IMPORT THÊM CartItemDetail Ở DÒNG NÀY:
from .views import CartCreate, AddCartItem, ViewCart, CartItemDetail

urlpatterns = [
    path('carts/', CartCreate.as_view()),
    path('carts/<int:customer_id>/', ViewCart.as_view()),
    
    path('cart-items/', AddCartItem.as_view()), # <--- CHÚ Ý: BẮT BUỘC PHẢI CÓ DẤU PHẨY Ở ĐÂY
    
    path('cart-items/<int:pk>/', CartItemDetail.as_view()),
]