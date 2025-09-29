from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializer import StokTakipSerializer
from .models import Stok_Takip
from django.db.models import F
from rest_framework import status
@api_view(['GET'])
def tum_stok(request):
    stoklar = Stok_Takip.objects.all()
    serializer = StokTakipSerializer(stoklar, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def stok_get(request,id):
    stok=Stok_Takip.objects.get(pk=id)
    serializer=StokTakipSerializer(stok)
    return Response(serializer.data)

@api_view(['GET'])
def stok_uyari_listesi(request):
    stoklar = Stok_Takip.objects.filter(Stok__lt=F("Uyari_Stok"))#Stok ile uyarı stoğu karşılaştırıyor,eğer uyarı stoğu stoktan yüksekse getirir
    Stok=list(stoklar.values_list("Stok", flat=True))
    uyari_stok = list(stoklar.values_list("Uyari_Stok", flat=True))

    serializer = StokTakipSerializer(stoklar, many=True)
    return Response({
        'mesaj': 'Stok uyarı stoğunun altına düştü',
        'data':serializer.data
    })

@api_view(['PUT'])
def stok_guncelle(request,id):
    stok = Stok_Takip.objects.get(pk=id)
    serializer = StokTakipSerializer(stok, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response({'mesaj':'stok güncellenirken hata meydana geldi'}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def stok_besten_dusuk(request):
    stoklar = Stok_Takip.objects.filter(Stok__lt=5)# Buradaki Stok_lt 5 den küçük olanları söylüyor
    serializer = StokTakipSerializer(stoklar, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def stok_biten_urunler(request):
    '''Stoğu biten ürünler'''
    stoklar = Stok_Takip.objects.filter(Stok=0)
    serializer = StokTakipSerializer(stoklar, many=True)
    return Response(serializer.data)
