from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializer import StokTakipSerializer
from .models import Stok_Takip
from django.db.models import F

@api_view(['GET'])
def tum_stok(request):
    stoklar = Stok_Takip.objects.all()
    serializer = StokTakipSerializer(stoklar, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def stok_uyari_listesi(request):
    stoklar = Stok_Takip.objects.filter(Stok__lt=F("Uyari_Stok"))#Stok ile uyarı stoğu karşılaştırıyor,eğer uyarı stoğu stoktan yüksekse getirir
    Stok=list(stoklar.values_list("Stok", flat=True))
    uyari_stok = list(stoklar.values_list("Uyari_Stok", flat=True))

    serializer = StokTakipSerializer(stoklar, many=True)
    return Response({
        'mesaj': 'Stok uyarı stoğunun altına düştü',
        'Stok': Stok,
        'uyarı_stok': uyari_stok,
        'detay': serializer.data
    })




# @api_view(['GET'])
# def stok_tükenmeye_yakin(request):
#     stoklar = Stok_Takip.objects.filter(Stok__lt=5)# Buradaki Stok_lt 5 den küçük olanları söylüyor
#     serializer = StokTakipSerializer(stoklar, many=True)
#     return Response(serializer.data)
