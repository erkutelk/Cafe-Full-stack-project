from django.urls import path
from .views import siparis_list,masaOlustur,siparisOlustur

urlpatterns = [
    path('siparis/', siparis_list),
    path('masa-olustur/', masaOlustur),
    path('siparis-olustur/', siparisOlustur),
]
