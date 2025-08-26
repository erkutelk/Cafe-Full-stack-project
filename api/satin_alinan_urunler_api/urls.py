from django.urls import path
from . import views

urlpatterns = [
    #Urun Alımı
    path('/urunler',views.liste),
    path('/urunler/<int:id>',views.alinan_urun_id_get),
    path('/urunler/create',views.create_alinanurun),
    path('/urunler/gunluk-toplam-fatura',views.GunlukFiyatToplam),
    path('/urunler/update/<int:id>',views.update_alinanUrun),
    path('/urunler/delete/<int:id>',views.update_alinanUrun_Delete),

    # Alinan Yer
    path('/urunler/alinanyer/list',views.AlinanYerGet),
    path('/urunler/alinanyer/create',views.AlinanYerPost),
    path('/urunler/alinanyer/guncelle/<int:id>',views.AlinanYerPut),
    path('/urunler/alinanyer/delete/<int:id>',views.AlinanYerDelete)




]
