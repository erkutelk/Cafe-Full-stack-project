from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializer import SiparisKalemiSerializer,SiparisSerializer,MasaSerializer
from masa_api.models import SiparisKalemi_model,Siparis_model,Masa_model
from rest_framework import status

@api_view(['GET'])
def siparis_list(request):
    menu = Siparis_model.objects.all()
    serializer =SiparisSerializer(menu, many=True)
    return Response(serializer.data)


# {
#     "id": 3,
#     "masaNumarası": 3,
#     "durum": true
# }
@api_view(['POST'])
def masaOlustur(request):
    serializer=MasaSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    return Response({'hata':f'Masa eklenirken hata meydana geldi{serializer.data}'},status=status.HTTP_400_BAD_REQUEST)



# {
#     "masa_id": 3,
#     "tamamlandi": false
# }

@api_view(['POST'])
def siparisOlustur(request):
    try:
        serializer=SiparisSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
    except Exception as e:
        return Response({'hata':f'Sipariş oluşturulurken hata meydana geldi{e}'},status=status.HTTP_400_BAD_REQUEST)

