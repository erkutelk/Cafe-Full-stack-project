from django.shortcuts import render
from satin_alinan_urunler_api.models import AlinanUrun,GunlukSiparisToplam,NeredenAlindi
from satin_alinan_urunler_api.serializer import AlinanUrunSerializer,NeredenAlindiSerializer,GunlukSiparisToplamSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from django.db.models import Q

@api_view(['GET'])
def liste(request):
    menu = AlinanUrun.objects.all()
    serializer = AlinanUrunSerializer(menu, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def alinan_urun_id_get(request,id):
    try:
        urunler=AlinanUrun.objects.get(pk=id)
        serializer=AlinanUrunSerializer(urunler)
        return Response(serializer.data)
    except:
        return Response({'error':"Eşleşen kayıt bulunamadı"},status=status.HTTP_404_NOT_FOUND)
    
@api_view(['POST'])
def create_alinanurun(request):
    serializer = AlinanUrunSerializer(data=request.data)
    print(serializer.initial_data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT'])
def update_alinanUrun(request,id):
    deger=AlinanUrun.objects.get(pk=id)
    serializer=AlinanUrunSerializer(deger,data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    
    return Response({'hata':'Eklenirken hata meydana geldi'},status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def update_alinanUrun_Delete(request,id):
    try:
        deger=AlinanUrun.objects.get(pk=id)
        deger.delete()
        return Response({'mesaj': 'Ürün başarıyla silindi'}, status=status.HTTP_200_OK)
    except:
        return Response({'hata':'Hata meydana geldi'},status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['GET'])
def GunlukFiyatToplam(request):
    GunlukToplam = GunlukSiparisToplam.objects.all()
    if not GunlukToplam.exists():
        return Response({"message":"Kayıt yok"}, status=status.HTTP_404_NOT_FOUND)
    
    serializer = GunlukSiparisToplamSerializer(GunlukToplam, many=True)
    return Response(serializer.data)



# Alinan Yer
@api_view(['GET'])
def AlinanYerGet(request):
    deger=NeredenAlindi.objects.all()
    serializer=NeredenAlindiSerializer(deger,many=True)
    return Response(serializer.data)

@api_view(['POST'])
def AlinanYerPost(request):
    serializer=NeredenAlindiSerializer(data=request.data)
    
    if serializer.is_valid():
        serializer.save()
        return Response({'status':'Eklendi',
                         'data':serializer.data},
                        )
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT'])
def AlinanYerPut(request,id):
    deger=NeredenAlindi.objects.get(pk=id)
    deger_value=NeredenAlindiSerializer(deger,data=request.data)
    if deger_value.is_valid():
        deger_value.save()
        return Response(deger_value.data)
    

@api_view(['DELETE'])
def AlinanYerDelete(request, id):
    try:
        value = NeredenAlindi.objects.get(pk=id)
        serializer=NeredenAlindiSerializer(value)
        value.delete()
        return Response(
            {"message": "silindi",
             'data':serializer.data},
            status=status.HTTP_200_OK
        )
    except NeredenAlindi.DoesNotExist:
        return Response(
            {"message": "Kayıt bulunamadı"},
            status=status.HTTP_404_NOT_FOUND
        )

