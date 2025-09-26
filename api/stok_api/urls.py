from django.urls import path
from . import views

urlpatterns = [
    path('stok/', views.tum_stok, name='stok-list'),
    path('stok-tukenmeye-yakin/', views.stok_uyari_listesi, name='stok-tukenmeye-yakin'),
    path('stok-guncelle/<int:id>', views.stok_guncelle, name='stok-guncelle'),
    path('stok-get/<int:id>', views.stok_get, name='stok-get'),
    path('stok-besten-dusuk/', views.stok_besten_dusuk, name='stok-besten-dusuk'),
    path('stok-biten-urunler/', views.stok_biten_urunler, name='stok-biten-urunler'),
    # path('stok/ekle',views.),
]
