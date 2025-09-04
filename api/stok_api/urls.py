from django.urls import path
from . import views

urlpatterns = [
    path('stok/guncelle',views.deger),
    # path('stok/ekle',views.),
]
