from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializer import SiparisKalemiSerializer
from masa_api.models import SiparisKalemi_model

# Create your views here.

@api_view(['GET'])
def siparis_list(request):
    menu = SiparisKalemi_model.objects.all()
    serializer = SiparisKalemiSerializer(menu, many=True)
    return Response(serializer.data)