from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializer import UrunSerializer
from menu_api.models import urun
from .models import Stok_Takip


from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializer import StokTakipSerializer
from .models import Stok_Takip

@api_view(['GET'])
def tum_stok(request):
    stoklar = Stok_Takip.objects.all()
    serializer = StokTakipSerializer(stoklar, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def stok_tükenmeye_yakin(request):
    stoklar = Stok_Takip.objects.filter(Stok__lt=5)# Buradaki Stok_lt 5 den küçük olanları söylüyor
    serializer = StokTakipSerializer(stoklar, many=True)
    return Response(serializer.data)
