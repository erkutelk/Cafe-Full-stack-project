# raporlar_api/views.py
from masa_api.serializer import MasaSerializer 
from masa_api.models import Masa_model

from masa_api.serializer import SiparisSerializer
from masa_api.models import Siparis_model

from rest_framework.response import Response
from rest_framework.decorators import api_view


@api_view(['GET'])
def masa_list(request):
    durum = request.query_params.get('durum')#Url den parametreyi almak için kullanılır 
    if durum is not None:
        masalar = Masa_model.objects.filter(durum=(durum.lower() == 'true'))
    else:
        masalar = Masa_model.objects.all()
    serializer = MasaSerializer(masalar, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def siparis_list(request):
    menu = Siparis_model.objects.all()
    serializer =SiparisSerializer(menu, many=True)
    return Response(serializer.data)