from rest_framework import serializers
from menu_api.models import urun, UrunKategori


class KategoriSerializer(serializers.ModelSerializer):
    class Meta:
        model = UrunKategori
        fields = ['id', 'kategoriName', 'durum']


class UrunSerializer(serializers.ModelSerializer):
    kategori = KategoriSerializer(read_only=True)

    kategori_id = serializers.PrimaryKeyRelatedField(
        queryset=UrunKategori.objects.all(),
        source='kategori',
        write_only=True
    )

    resim = serializers.ImageField(required=False, allow_null=True)
    tarih = serializers.DateField(read_only=True)

    class Meta:
        model = urun
        fields = ['id', 'isim', 'fiyat', 'resim', 'kategori', 'kategori_id', 'durum', 'tarih']
