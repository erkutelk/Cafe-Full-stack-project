from django.urls import path
from .views import siparis_list

urlpatterns = [
    path('siparis/', siparis_list),
]
