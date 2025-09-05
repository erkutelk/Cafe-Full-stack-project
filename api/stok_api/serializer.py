from rest_framework import serializers
from menu_api.models import urun, UrunKategori 
from .models import Stok_Takip

# Kategori Serializer
class UrunKategoriSerializer(serializers.ModelSerializer):
    class Meta:
        model = UrunKategori
        fields = ['id', 'kategoriName', 'durum']


class UrunSerializer(serializers.ModelSerializer):
    kategori = UrunKategoriSerializer(read_only=True)
    class Meta:
        model = urun
        fields = ['id', 'isim', 'fiyat', 'resim', 'durum','tarih','kategori' ]


class StokTakipSerializer(serializers.ModelSerializer):
    Menu_Urun_ID = UrunSerializer(read_only=True)
    class Meta:
        model = Stok_Takip
        fields = ['id', 'Son_Guncelleme', 'Stok', 'Menu_Urun_ID','Uyari_Stok']
