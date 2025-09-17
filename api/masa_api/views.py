from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializer import SiparisKalemiSerializer,SiparisSerializer,MasaSerializer
from masa_api.models import SiparisKalemi_model,Siparis_model,Masa_model
from rest_framework import status


@api_view(['POST'])
def masaOlustur(request):
    serializer=MasaSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    return Response({'hata':f'Masa eklenirken hata meydana geldi{serializer.data}'},status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def MasaList(request):
    menu = Masa_model.objects.all()
    serializer =MasaSerializer(menu, many=True)
    return Response(serializer.data)



@api_view(['DELETE'])
def MasaSil(request, id):
    try:
        masa = Masa_model.objects.get(pk=id)
        masa.delete()
        return Response({'mesaj': 'Başarıyla silindi'}, status=status.HTTP_200_OK)
    except Masa_model.DoesNotExist:
        return Response({'mesaj': 'Bu id değeri mevcut değil'}, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        # Diğer hatalar için
        return Response({'mesaj': f'Hata oluştu: {str(e)}'}, status=status.HTTP_400_BAD_REQUEST)



@api_view(['PUT'])
def MasaUpdata(request,id):
    masa=Masa_model.objects.get(pk=id)
    serializer=MasaSerializer(masa,data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response({'hata':'Hata Meydana geldi'})

@api_view(['GET'])
def MasaGet(request,id):
    masa=Masa_model.objects.get(pk=id)
    serializer=MasaSerializer(masa)
    return Response(serializer.data)


@api_view(['POST'])
def siparisOlustur(request):
    try:
        serializer=SiparisSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
    except Exception as e:
        return Response({'hata':f'Sipariş oluşturulurken hata meydana geldi{e}'},status=status.HTTP_400_BAD_REQUEST)


from stok_api.models import Stok_Takip

@api_view(['POST'])
def siparisKalemiCreate(request):
    data = request.data
    siparis_id = data.get('siparis_id')
    urun_id = data.get('urun_id')
    adet = int(data.get('adet', 1))#Müşterinin istediği adet

    try:
        stok_obj = Stok_Takip.objects.get(Menu_Urun_ID=urun_id)#Stokta olan miktar
        if stok_obj.Stok < adet:
            return Response({"hata": f"{stok_obj.Menu_Urun_ID.isim} stokta yeterli değil!"}, status=status.HTTP_400_BAD_REQUEST)
    except Stok_Takip.DoesNotExist:
        return Response({"hata": "Stok kaydı bulunamadı!"}, status=status.HTTP_400_BAD_REQUEST)

    # Aynı sipariş kalemi var mı kontrol et
    kalem, created = SiparisKalemi_model.objects.get_or_create(#Eğer sipariş varsa ekle yoksa yeninde oluştur
        siparis_id=siparis_id,
        urun_id=urun_id,
        defaults={'adet': 0, 'notlar': data.get('notlar', '')}
    )

    # Yeni eklenen miktarı ekle
    kalem.adet += adet #Müştrei aynı üründen sipariş verdiğinde onun üzerine yaz
    kalem.save()

    # Stoktan düş
    stok_obj.Stok -= adet #Müşteri sipariş verdiğinde stoktan düş
    stok_obj.save()

    serializer = SiparisKalemiSerializer(kalem)
    return Response(serializer.data, status=status.HTTP_201_CREATED)



@api_view(['POST'])
def siparisTamamla(request, id):
    from datetime import datetime
    try:
        siparis = Siparis_model.objects.filter(masa_id=id, tamamlandi=False).first()
        if not siparis:
            return Response({'Hata': 'Aktif sipariş bulunamadı'}, status=status.HTTP_400_BAD_REQUEST)

        # Silmek yerine tamamlandı işaretle
        siparis.tamamlandi = True
        siparis.siparisKapatildi=datetime.now()
        siparis.save()

        masa = Masa_model.objects.get(pk=id)
        masa.durum = False
        masa.save()

        return Response({'Mesaj': f"Masa {masa.masaNumarası} boşaltıldı ve sipariş kapatıldı"},
                        status=status.HTTP_200_OK)
    except Exception as e:
        return Response({"hata": str(e)}, status=status.HTTP_400_BAD_REQUEST)



@api_view(['GET'])
# Müşteri bir daha sipariş vermek istediğinde bunu kullanıyoruz
def siparis_list(request):
    menu = Siparis_model.objects.all()
    serializer =SiparisSerializer(menu, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def SiparisGet(request, id):
    aktif_siparisler = Siparis_model.objects.filter(masa_id=id, tamamlandi=False)
    if not aktif_siparisler.exists():
        return Response([], status=status.HTTP_200_OK)
    serializer = SiparisSerializer(aktif_siparisler, many=True)
    return Response(serializer.data)

    
@api_view(['GET'])
def TamamlananSiparisler(self):
    tamamlananSiparisler=Siparis_model.objects.filter(tamamlandi=True)
    serializer=SiparisSerializer(tamamlananSiparisler,many=True)
    if not tamamlananSiparisler.exists():#eğer sipariş yoksa bu mesajı göster exits bize true false biçimi döndürür
        return Response({'mesaj':'Hata tamamlanmamış sipariş bulunmamakte'},status=status.HTTP_204_NO_CONTENT)
    
    serializer = SiparisSerializer(tamamlananSiparisler, many=True)
    return Response(serializer.data)
        
