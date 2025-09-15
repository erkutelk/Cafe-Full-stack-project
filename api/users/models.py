from django.db import models
from django.contrib.auth.models import AbstractUser

#Kullanıcı giriş yapacağına django içindeki user modelini çağırıyoruz
class CustomUser(AbstractUser):
    phone = models.CharField(max_length=20, blank=True, null=True)
    role = models.CharField(max_length=20, choices=[("admin", "Admin"), ("staff", "Staff")], default="staff")
