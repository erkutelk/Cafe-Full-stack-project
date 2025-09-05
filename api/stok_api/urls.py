from django.urls import path
from . import views

urlpatterns = [
    path('stok/', views.deger, name='stok-list'),
    # path('stok/ekle',views.),
]
