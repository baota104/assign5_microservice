from django.contrib import admin
from django.urls import path, include # Nhớ import chữ include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('app.urls')), # Dòng này nối API của app ra ngoài
]