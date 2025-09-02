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



@api_view(['PUT'])
def MasaUpdata(request,id):
    masa=Masa_model.objects.get(pk=id)
    serializer=MasaSerializer(masa,data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response({'hata':'Hata Meydana geldi'})






@api_view(['POST'])
def siparisOlustur(request):
    try:
        serializer=SiparisSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
    except Exception as e:
        return Response({'hata':f'Sipariş oluşturulurken hata meydana geldi{e}'},status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def siparisKalemiCreate(request):
    serializer=SiparisKalemiSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)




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
        
