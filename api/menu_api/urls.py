from django.urls import path
from . import views

urlpatterns = [
    path('create/',views.create_urun),
    path('list/',views.liste),

    path('menu-dashboard/',views.dashboardMenu),

    path('menu/<int:id>',views.book_id_get),
    path('update/<int:id>',views.updata_urun),
    path('delete/<int:id>',views.urun_sil),
    path('search/<str:text>',views.search),

    path('kategori/',views.urunKategori),
    path('kategori/<int:id>', views.kategori_getir),
    path('kategori/create',views.urunKategoriCreate),
    path('kategori/update/<int:id>',views.kategoriGuncelleme),
    path('kategori/delete/<int:id>',views.kategoriSil),
]
