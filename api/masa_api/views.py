from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializer import SiparisKalemiSerializer,SiparisSerializer
from masa_api.models import SiparisKalemi_model,Siparis_model


@api_view(['GET'])
def siparis_list(request):
    menu = Siparis_model.objects.all()
    serializer =SiparisSerializer(menu, many=True)
    return Response(serializer.data)