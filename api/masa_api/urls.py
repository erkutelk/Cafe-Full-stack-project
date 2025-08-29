from django.urls import path
from .views import siparis_list,masaOlustur,siparisOlustur,MasaList,MasaDelete,MasaUpdata,siparisKalemiCreate

urlpatterns = [
    path('masa-list/', MasaList),
    path('masa-delete/<int:id>', MasaDelete),
    path('masa-update/<int:id>',MasaUpdata ),
    path('masa-olustur/', masaOlustur),



    path('siparis-kalemi/list', siparis_list),
    path('siparis-kalemi/create',siparisKalemiCreate),
    path('siparis-olustur/', siparisOlustur),
    
    path('siparis-olustur/siparis-create', siparisOlustur),
]
