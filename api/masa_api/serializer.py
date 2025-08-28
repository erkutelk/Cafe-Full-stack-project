from rest_framework import serializers
from .models import Masa_model, Siparis_model, SiparisKalemi_model
from menu_api.models import urun as UrunModel

class UrunSerializer(serializers.ModelSerializer):
    class Meta:
        model=UrunModel
        fields=['id','isim','fiyat','resim','kategori']

class SiparisKalemiSerializer(serializers.ModelSerializer):
    urun = UrunSerializer(read_only=True)
    urun_id = serializers.PrimaryKeyRelatedField(
        queryset=UrunModel.objects.all(),
        source='urun',
        write_only=True
    )
    siparis_id = serializers.PrimaryKeyRelatedField(
        queryset=Siparis_model.objects.all(),
        source='siparis',
        write_only=True
    )

    class Meta:
        model = SiparisKalemi_model
        fields = ['id', 'urun', 'urun_id', 'siparis_id', 'adet', 'notlar']

class MasaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Masa_model
        fields = ['id', 'masaNumarası', 'durum']

class SiparisSerializer(serializers.ModelSerializer):
    # Sipariş verilen ürünler
    kalemler=SiparisKalemiSerializer(many=True,read_only=True)
    #Masa Veritabanı: hangi masa hangi ürünü vermiş
    masa = MasaSerializer(read_only=True)
    masa_id = serializers.PrimaryKeyRelatedField(
    queryset=Masa_model.objects.all(),
    source='masa',
    write_only=True
    )

    class Meta:
        model=Siparis_model
        fields = ['id', 'masa', 'masa_id', 'tarih', 'tamamlandi', 'kalemler']

