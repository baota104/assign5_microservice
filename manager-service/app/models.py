from django.db import models

class Manager(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=50) # Thêm trường này
    level = models.CharField(max_length=50, default='Branch Manager')