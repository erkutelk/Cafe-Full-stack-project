from django.urls import path
from . import views

urlpatterns = [
    path('stok/', views.tum_stok, name='stok-list'),
    path('stok-tukenmeye-yakin/', views.stok_uyari_listesi, name='stok-tukenmeye-yakin'),
    path('stok-guncelle/<int:id>', views.stok_guncelle, name='stok-guncelle'),
    path('stok-get/<int:id>', views.stok_get, name='stok-get'),
    # path('stok/ekle',views.),
]
