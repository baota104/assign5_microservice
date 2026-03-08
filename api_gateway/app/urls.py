from django.urls import path
from .views import (
    login_view, logout_view, customer_dashboard, staff_dashboard, manager_dashboard,
    view_cart, add_to_cart, checkout_view, place_order, tracking_view,remove_from_cart,
    add_book_gateway,book_detail, submit_review
)

urlpatterns = [
    path('', login_view, name='login_view'),
    path('logout/', logout_view, name='logout_view'),
    path('customer/', customer_dashboard, name='customer_dashboard'),
    path('staff/', staff_dashboard, name='staff_dashboard'),
    path('manager/', manager_dashboard, name='manager_dashboard'),
    
    path('cart/', view_cart, name='view_cart'),
    path('cart/add/', add_to_cart, name='add_to_cart'),
    path('checkout/', checkout_view, name='checkout_view'),
    path('place-order/', place_order, name='place_order'),
    path('tracking/', tracking_view, name='tracking_view'),
    
    path('books/', add_book_gateway, name='add_book_gateway'),
    path('cart/remove/<int:item_id>/', remove_from_cart, name='remove_from_cart'),
    path('book/<int:book_id>/', book_detail, name='book_detail'),
    path('submit-review/', submit_review, name='submit_review'),
]