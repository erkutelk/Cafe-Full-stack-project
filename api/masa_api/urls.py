from django.urls import path
from masa_api import views

urlpatterns = [
    path('masa-list/', views.MasaList),
    path('masa-delete/<int:id>', views.MasaDelete),
    path('masa-update/<int:id>',views.MasaUpdata ),
    path('masa-olustur/', views.masaOlustur),



    path('siparis-kalemi/list', views.siparis_list),
    path('siparis-kalemi/create',views.siparisKalemiCreate),
    path('siparis-olustur/', views.siparisOlustur),
    
    path('siparis-olustur/siparis-create', views.siparisOlustur),

    path('siparis-kapat/<int:id>',views.siparisTamamla)
]
