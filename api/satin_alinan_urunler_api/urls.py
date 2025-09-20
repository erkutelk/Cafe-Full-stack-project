from django.urls import path
from . import views

urlpatterns = [
    #Urun Alımı
    path('urunler',views.liste),
    path('urunler/<int:id>',views.alinan_urun_id_get),
    path('urunler/create',views.create_alinanurun),
    path('urunler/gunluk-toplam-fatura',views.GunlukFiyatToplam),
    path('urunler/update/<int:id>',views.update_alinanUrun),
    path('urunler/delete/<int:id>',views.update_alinanUrun_Delete),

    # Alinan Yer
    path('list',views.AlinanYerGet),
    path('create',views.AlinanYerPost),
    path('guncelle/<int:id>',views.AlinanYerPut),
    path('delete/<int:id>',views.AlinanYerDelete),
    path('tedarikci/<int:id>',views.tedarikci),

    path('fatura',views.fatura_olustur),
    path('tum-faturalar',views.tum_faturalar),
    path('fatura/<int:id>',views.fatura_get),
    path('fatura-ara/',views.fatura_search)




]
