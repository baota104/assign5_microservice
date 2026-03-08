# urls.py
from django.urls import path
from .views import StaffListCreate, StaffAddBook

urlpatterns = [
    path('staff/', StaffListCreate.as_view()),
    path('staff/add-book/', StaffAddBook.as_view()),
]