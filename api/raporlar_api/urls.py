from django.urls import path
from . import views
urlpatterns = [
    #MASALAR
    path('masa-sayisi/',views.masa_list),

    #SIPARISLER
    path('siparisler/',views.siparis_list)
]
