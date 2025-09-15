
from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('api/', include('menu_api.urls')),
    path('api/alinan-urun/', include('satin_alinan_urunler_api.urls')),
    path('api/siparis-olusturma/', include('masa_api.urls')),
    path('',include('stok_api.urls')),
    path('',include('raporlar_api.urls')),
    path('users/',include('users.urls')),
    path('admin/', admin.site.urls),
]
