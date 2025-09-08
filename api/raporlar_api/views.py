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
    import locale
    from datetime import datetime
    liste=[]
    locale.setlocale(locale.LC_TIME, "tr_TR.UTF-8")
    menu = Siparis_model.objects.filter(tamamlandi=True)
    serializer =SiparisSerializer(menu, many=True)

    for a in serializer.data:
        dt = datetime.fromisoformat(a.get('tarih'))
        liste.append(dt.strftime("%A"))
    
    en_cok_gün=max(liste)
    en_az_gün=min(liste)

    return Response({
        "En çok sipariş verilen gün": en_cok_gün,
        "En az sipariş verilen gün":en_az_gün
    })


@api_view(['GET'])
def en_cok_siparis_oturulan_masa(request):
    from collections import Counter# Buradaki counter liste içerisinde en çok tekrar eden en az tekrar edeni bulmak için kullanılır

    listee=[]
    model_siparis=Siparis_model.objects.filter(tamamlandi=True)
    serializer=SiparisSerializer(model_siparis,many=True)
    for a in serializer.data:
        listee.append({'Masa Numarası':a['masa']['id']})
    
    masa_numaralari = [a['Masa Numarası'] for a in listee]
    sayac = Counter(masa_numaralari)
    en_cok_tekrar_eden,en_cok_tekrar_eden_adet=sayac.most_common(1)[0]
    print(en_cok_tekrar_eden,'---',en_cok_tekrar_eden_adet)

    return Response({
        'En çok sipariş verilen masa id': en_cok_tekrar_eden,
        'Kaç Kez Tekrar etti': f'{en_cok_tekrar_eden_adet} Adet',
    })
