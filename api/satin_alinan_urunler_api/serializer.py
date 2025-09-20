from rest_framework import serializers
from .models import AlinanUrun, NeredenAlindi, GunlukSiparisToplam, AlinanUrunlerFatura, FaturaUrun
import re

class NeredenAlindiSerializer(serializers.ModelSerializer):
    class Meta:
        model = NeredenAlindi
        fields = ['id', 'Satici_ismi','yetkili_kisi','telefon_no','mail_adresi','adres','ozel_notlar']

class AlinanUrunSerializer(serializers.ModelSerializer):
    alinan_yer = NeredenAlindiSerializer(read_only=True)
    alinan_yer_id = serializers.PrimaryKeyRelatedField(
        queryset=NeredenAlindi.objects.all(),
        source='alinan_yer',
        write_only=True
    )

    class Meta:
        model = AlinanUrun
        fields = ['id', 'isim', 'birim', 'birim_fiyat', 'tarih', 'alinan_yer', 'alinan_yer_id', 'aciklama']
        read_only_fields = ['tarih']

from rest_framework import serializers
from .models import FaturaUrun, AlinanUrun

class FaturaUrunSerializer(serializers.ModelSerializer):
    urun = serializers.PrimaryKeyRelatedField(queryset=AlinanUrun.objects.all())
    urun_isim = serializers.CharField(source='urun.isim', read_only=True)
    birim_fiyat = serializers.DecimalField(source='urun.birim_fiyat', max_digits=10, decimal_places=2, read_only=True)
    alinan_yer_isim = serializers.CharField(source='alinan_yer.Satici_ismi', read_only=True)

    class Meta:
        model = FaturaUrun
        fields = ['urun','urun_isim','birim_fiyat','miktar','alinan_yer_isim']

    def get_toplam_fiyat(self, obj):
        return obj.urun.birim_fiyat * obj.miktar


class AlinanUrunlerFaturaSerializer(serializers.ModelSerializer):
    urunler = FaturaUrunSerializer(source='faturaurun_set', many=True)
    toplam_tutar = serializers.ReadOnlyField()

    class Meta:
        model = AlinanUrunlerFatura
        fields = ['id', 'fatura_tarih', 'toplam_tutar', 'urunler']

    def create(self, validated_data):
        urunler_data = validated_data.pop('faturaurun_set', [])
        fatura = AlinanUrunlerFatura.objects.create(**validated_data)
        for item in urunler_data:
            FaturaUrun.objects.create(
                fatura=fatura,
                urun=item['urun'],
                miktar=item['miktar']
            )
        return fatura

class GunlukSiparisToplamSerializer(serializers.ModelSerializer):
    class Meta:
        model = GunlukSiparisToplam
        fields = ['tarih', 'günlük_toplam']

class TumFaturalarSerializer(serializers.ModelSerializer):
    fatura_tarih = serializers.DateTimeField(format="%Y-%m-%d %H:%M")

    class Meta:
        model = AlinanUrunlerFatura
        fields = ["id", "fatura_tarih", "toplam_tutar"]


