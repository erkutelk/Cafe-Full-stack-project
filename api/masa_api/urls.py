from django.urls import path
from masa_api import views

urlpatterns = [
    path('masa-list/', views.MasaList),
    path('masa-update/<int:id>',views.MasaUpdata ),
    path('masa-olustur/', views.masaOlustur),
    path('masa/<int:id>', views.MasaGet),
    path('masa-sil/<int:id>',views.MasaSil),


    path('siparis-kalemi/create',views.siparisKalemiCreate),

    
    path('siparis-olustur/siparis-create', views.siparisOlustur),
    path('siparis-kalemi/list', views.siparis_list),
    path('siparis/<int:id>',views.SiparisGet),

    path('siparis-kapat/<int:id>',views.siparisTamamla),


    path('tamamlanan-siparisler',views.TamamlananSiparisler)
]
