from rest_framework import serializers
from .models import AlinanUrun,NeredenAlindi,GunlukSiparisToplam
import re



class NeredenAlindiSerializer(serializers.ModelSerializer):
    Satici_ismi = serializers.CharField(
    max_length=100,
    error_messages={
        'blank': 'Satıcı ismi boş olamaz.',
        'required': 'Satıcı ismi gereklidir.'
    }
    )

    class Meta:
        model = NeredenAlindi
        fields = ['id', 'Satici_ismi']
    

    # Burası view dışında kontrol etmek için kullanılır, değer buradan kontrol edilir
    def validate_Satici_ismi(self, value):
        if len(value.strip()) < 3:
            raise serializers.ValidationError('Satıcı ismi en az 3 karakter olmalı')
        
        # Burası sadece harf rakam boşluk kontrolü yapar, emoji girmek istediğimizde hata verir
        if not re.match(r'^[\w\s]+$', value):
                raise serializers.ValidationError('Satıcı ismi sadece harf, sayı ve boşluk içerebilir.')
        
        return value




class AlinanUrunSerializer(serializers.ModelSerializer):
    alinan_yer = NeredenAlindiSerializer(read_only=True)
    birim = serializers.ChoiceField(
        choices=[choice[0] for choice in AlinanUrun._meta.get_field('birim').choices],
        error_messages={
            'invalid_choice': "Lütfen geçerli bir birim girin. Örnek: adet, kg, lt, paket"
        }
    )
    # AlinanUrun._meta.get_field('birim') Model alanındaki birim alanını alır
    # choices modeldeki tanımlı değerler listesini alır
    # [choice[0] for choice in ...] Sadece veritabanına kaydedilecek verilerin listesi için kullanılır


    alinan_yer_id = serializers.PrimaryKeyRelatedField(    
        queryset=NeredenAlindi.objects.all(),
        source='alinan_yer',
        write_only=True
    )

    class Meta:
        model = AlinanUrun
        fields = [
            'id', 'isim', 'miktar', 'birim', 'birim_fiyat',
            'toplam_fiyat', 'tarih', 'alinan_yer', 'alinan_yer_id', 'aciklama'
        ]
        read_only_fields = ['toplam_fiyat', 'tarih']

    def validate_isim(self, value):
        if len(value.strip()) < 2:
            raise serializers.ValidationError("İsim en az 2 karakter olmalı")
        return value

    def validate_miktar(self, value):
        if value <= 0:
            raise serializers.ValidationError("Miktar 0 veya negatif olamaz")
        return value
    


class GunlukSiparisToplamSerializer(serializers.ModelSerializer):
    class Meta:
        model=GunlukSiparisToplam
        fields=['tarih','günlük_toplam']
