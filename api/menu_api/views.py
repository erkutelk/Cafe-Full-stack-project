from django.shortcuts import render
from menu_api.models import urun,UrunKategori
from menu_api.serializer import UrunSerializer,KategoriSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from django.db.models import Q


@api_view(['GET'])
def liste(request):
    menu = urun.objects.all()
    serializer = UrunSerializer(menu, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def dashboardMenu(request):
    toplam_urun = urun.objects.count()
    aktif_urun = urun.objects.filter(durum=True).count()
    pasif_urun = urun.objects.filter(durum=False).count()
    toplam_kategori = UrunKategori.objects.count()

    # Response
    data = {
        'toplam-urun': toplam_urun,
        'aktif-urun': aktif_urun,
        'pasif-urun': pasif_urun,
        'toplam-kategori': toplam_kategori
    }

    return Response(data, status=status.HTTP_200_OK)


@api_view(['GET'])
def search(request,text):
    menu=urun.objects.filter(Q(isim__icontains=text) |Q (fiyat__icontains=text))
    serializer=UrunSerializer(menu,many=True)
    return Response(serializer.data)

@api_view(['POST'])
def create_urun(request):
    hata=kontrol(request.data)
    if hata:
        return Response({'hata':hata},status=status.HTTP_400_BAD_REQUEST)
    
    serializer = UrunSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def book_id_get(request,id):
    try:
        urunler=urun.objects.get(pk=id)
        serializer=UrunSerializer(urunler)
        return Response(serializer.data)
    except:
        return Response({'error':"Eşleşen kayıt bulunamadı"},status=status.HTTP_404_NOT_FOUND)

@api_view(['PUT'])
def updata_urun(request,id):
    hata=kontrol(request.data)
    if hata:
        return Response({'hata':hata},status=status.HTTP_400_BAD_REQUEST)

    urunler=urun.objects.get(pk=id)
    serializer = UrunSerializer(urunler, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)

@api_view(['DELETE'])
def urun_sil(request, id):
    try:
        urun_obj = urun.objects.get(pk=id)
        urun_obj.delete()
        return Response({'mesaj': 'Ürün başarıyla silindi'}, status=status.HTTP_200_OK)
    except urun.DoesNotExist:
        return Response({'hata': 'Eşleşen ürün bulunamadı'}, status=status.HTTP_404_NOT_FOUND)

def kontrol(text):
    isim = text.get('isim', '') 
    fiyat = text.get('fiyat','')
    kategori = text.get('kategori',"")

    if len(isim) == 0:
        return 'Lütfen 0 dan büyük değer giriniz'
    elif any(char.isdigit() for char in isim):
        return 'İsim alanına sayı giremezsiniz!'

    if fiyat == 0 or fiyat == "" or fiyat is None:
        return 'Lütfen bir fiyat değeri giriniz'
    if str(fiyat).startswith('-'):
        return 'Fiyat negatif olamaz!'
    try:
        float(fiyat)
    except ValueError:
        return 'Fiyat alanına sadece sayı girilebilir!'

    # try:
    #     int(kategori)
    # except (ValueError, TypeError):
    #     return 'Lütfen geçerli bir kategori seçiniz'

    return None

# Urun Kategori

@api_view(['GET'])
def urunKategori(request):
    durum = request.query_params.get('durum')#Url den parametreyi almak için kullanılır 
    if durum=='aktif':
        #Aktifler
        menu = UrunKategori.objects.filter(durum=1)
    elif durum=='pasif':
        menu=UrunKategori.objects.filter(durum=0)
    
    else:
        menu=UrunKategori.objects.all()
    serializer = KategoriSerializer(menu, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def kategori_getir(request, id):
    kategori = UrunKategori.objects.get(pk=id)
    serializer = KategoriSerializer(kategori)
    return Response(serializer.data)

@api_view(['GET'])
def toplamKategoriSayisi(request):
    menu = UrunKategori.objects.all()
    serializer = KategoriSerializer(menu, many=True)
    toplam_kategori_sayisi=len(serializer.data)
    return Response({'kategori-sayisi':toplam_kategori_sayisi},status=status.HTTP_200_OK)


@api_view(['POST'])
def urunKategoriCreate(request):
    """
    {
    "kategoriName":"str"
    }
    """
    serializer = KategoriSerializer(data=request.data)
    deger=serializer.initial_data['kategoriName']
    if UrunKategori.objects.filter(kategoriName=deger):
        return Response({'hata':'Aynı isime sahip bir kategori mevcut'},status.HTTP_400_BAD_REQUEST)

    if not deger.strip():
        return Response({'hata': 'Kategori ismi boş olamaz'}, status=status.HTTP_400_BAD_REQUEST)

    else:
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        

@api_view(['PUT'])
def kategoriGuncelleme(request,id):
    urunler = UrunKategori.objects.get(pk=id)
    serializer = KategoriSerializer(urunler, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
def kategoriSil(request, id):
    try:
        urun_obj = UrunKategori.objects.get(pk=id)
        urun_obj.delete()
        return Response({'mesaj': 'Kategori başarıyla silindi'}, status=status.HTTP_204_NO_CONTENT)
    except urun.DoesNotExist:
        return Response({'hata': 'Eşleşen ürün kategori bulunamadı'}, status=status.HTTP_404_NOT_FOUND)