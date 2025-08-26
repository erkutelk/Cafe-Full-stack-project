from django.urls import path
from .views import siparis_list,masaOlustur

urlpatterns = [
    path('siparis/', siparis_list),
    path('masa-olustur/', masaOlustur),
]
