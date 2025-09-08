from django.urls import path
from . import views
urlpatterns = [
    #MASALAR
    path('masa-sayisi/',views.masa_list),

    #SIPARISLER
    path('siparisler/',views.siparis_list),

    #En Çok Oturulan Masa
    path('en-cok-sipariş-verilen-masa/',views.en_cok_siparis_oturulan_masa),

    # Ortalama Gelen müşteri sayısı
    path('ortalama-gelen-musteri-sayisi/',views.ortalama_gelen_musteri_sayisi)

]
