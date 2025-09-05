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
def deger(request):
    stoklar = Stok_Takip.objects.all()
    serializer = StokTakipSerializer(stoklar, many=True)
    return Response(serializer.data)