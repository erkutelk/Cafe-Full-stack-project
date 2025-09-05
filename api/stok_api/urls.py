from django.urls import path
from . import views

urlpatterns = [
    path('stok/', views.tum_stok, name='stok-list'),
    path('stok-tukenmeye-yakin/', views.stok_uyari_listesi, name='stok-tukenmeye-yakin'),
    # path('stok/ekle',views.),
]
