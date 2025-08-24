import pytest
from tests.api_pom import apiTest
# from api_pom import apiTest

class TestAPI:
    SATIN_ALINAN_URUN_EKLEME = 'http://127.0.0.1:8000/api/alinan-urun/urunler/create'
    SATIN_ALINAN_URUN_SILME = 'http://127.0.0.1:8000/api/alinan-urun/urunler/delete/'
    SATIN_ALINAN_URUN_GUNCELLEME = 'http://127.0.0.1:8000/api/alinan-urun/urunler/update/'

    @pytest.mark.parametrize('isim,miktar,birim,birim_fiyat,alinan_yer_id,aciklama,hata', [
        (None, 1, 'adet', '121', '1', 'Deneme Text', {'isim': ['This field is required.']}),
        ('Kahve', None, 'adet', '121', '1', 'Deneme Text', {'miktar': ['This field is required.']}),
        ('Kahve', '1', 'sdsd', '121', '1', 'Deneme Text', {'birim': ['Lütfen geçerli bir birim girin. Örnek: adet, kg, lt, paket']}),
        ('Kahve', '1', None, '121', '1', 'Deneme Text', {'birim': ['This field is required.']}),
        ('Kahve', '1', 'adet', None, '1', 'Deneme Text', {'birim_fiyat': ['This field is required.']}),
        ('Kahve', '1', 'adet', '121', None, 'Deneme Text', {'alinan_yer_id': ['This field is required.']}),
        ('Kahve', '1', 'adet', '121', '1', 'Deneme Text', None),
        ('Kahve', '121', 'adet', '121', '1', 'Deneme Text', None),
        ('😎😎😎😎', '121', 'adet', '121', '1', '😎😎😎😎', None),
    ])
    @pytest.mark.create
    def test_alinan_urun_ekleme(self, isim, miktar, birim, birim_fiyat, alinan_yer_id, aciklama, hata):
        data = {
            "isim": isim,
            "miktar": miktar,
            "birim": birim,
            "birim_fiyat": birim_fiyat,
            "alinan_yer_id": alinan_yer_id,
            "aciklama": aciklama,
        }

        deger = apiTest('Alınan ürünler Post isteği')
        response = deger.create(url=self.SATIN_ALINAN_URUN_EKLEME, data=data, files=None)
        response_json = response.json() if response.content else {}

        if hata:
            assert response_json == hata, f'Hata {response_json} Beklenen: {hata}'
        else:
            assert response.status_code in [200, 201], f'Hata {response.text} Beklenen status: 200 veya 201'

    @pytest.mark.get_all
    def test_tum_urunler_get(self, url='api/alinan-urun/urunler'):
        deger = apiTest('Alınan ürünler tüm ürünleri getirme get isteği')
        assert deger.get_all(url).status_code == 200, f'Hata meydana geldi {url}'

    @pytest.mark.degere
    def test_eklenen_son_kayit_listede_gözükme_kontrolu(self, url='http://127.0.0.1:8000/api/alinan-urun/urunler'):
        deger = apiTest('Alınan ürünler id değerine göre get isteği')
        data = {
            "isim": 'Kahve',
            "miktar": '121',
            "birim": 'adet',
            "birim_fiyat": '121',
            "alinan_yer_id": '1',
            "aciklama": 'Deneme Text',
        }

        response = deger.create(url=self.SATIN_ALINAN_URUN_EKLEME, data=data, files=None)
        response_json = response.json()
        eklenenSonKayit = response_json.get('id')

        tum_satin_alinan_veriler = deger.get_by_id(f'api/alinan-urun/urunler/{eklenenSonKayit}')
        SonSatinAlinanUrunID = tum_satin_alinan_veriler.json()

        assert response_json.get('id') == SonSatinAlinanUrunID.get('id')
        assert response_json.get('isim') == SonSatinAlinanUrunID.get('isim')
        assert response_json.get('miktar') == SonSatinAlinanUrunID.get('miktar')
        assert response_json.get('birim') == SonSatinAlinanUrunID.get('birim')
        assert response_json.get('birim_fiyat') == SonSatinAlinanUrunID.get('birim_fiyat')
        assert response_json.get('alinan_yer_id') == SonSatinAlinanUrunID.get('alinan_yer_id')
        assert response_json.get('aciklama') == SonSatinAlinanUrunID.get('aciklama')

    @pytest.mark.delete
    def test_urun_silme(self):
        deger = apiTest('Alınan ürünler id değerine göre get isteği')
        data = {
            "isim": 'naberrer',
            "miktar": '121',
            "birim": 'adet',
            "birim_fiyat": '121',
            "alinan_yer_id": '1',
            "aciklama": 'Deneme Text',
        }
        
        response = deger.create(url=self.SATIN_ALINAN_URUN_EKLEME, data=data, files=None)
        response_json = response.json()
        eklenenSonKayit = response_json.get('id')

        response_delete = deger.delete(f'{self.SATIN_ALINAN_URUN_SILME}{eklenenSonKayit}')
        assert response_delete.status_code == 200

    @pytest.mark.update
    def test_satin_alinan_urun_guncelleme(self):
        data = {
            "isim": 'Kahve',
            "miktar": '121',
            "birim": 'adet',
            "birim_fiyat": '121',
            "alinan_yer_id": '1',
            "aciklama": 'Deneme Text',
        }

        deger = apiTest()
        response = deger.create(url=self.SATIN_ALINAN_URUN_EKLEME, data=data, files=None)
        response_data = response.json()
        urun_id = response_data.get("id")

        yeni_data = {
            "isim": 'güncell',
            "miktar": '121',
            "birim": 'adet',
            "birim_fiyat": '121',
            "alinan_yer_id": '1',
            "aciklama": 'Deneme Text',
        }

        guncelleme = deger.put(f'{self.SATIN_ALINAN_URUN_GUNCELLEME}{urun_id}', data=yeni_data, files=None)
        Guncelleme_json = guncelleme.json()
        assert guncelleme.status_code == 200
        assert Guncelleme_json.get('isim') == yeni_data['isim']
        assert float(Guncelleme_json.get('miktar')) == float(yeni_data['miktar'])
        assert Guncelleme_json.get('birim') == yeni_data['birim']
        assert float(Guncelleme_json.get('birim_fiyat')) == float(yeni_data['birim_fiyat'])
        assert str(Guncelleme_json.get('alinan_yer', {}).get('id')) == yeni_data['alinan_yer_id']
        assert Guncelleme_json.get('aciklama') == yeni_data['aciklama']

    @pytest.mark.id_kontrol
    def test_id_deger_var_mi_kontrol(self):
        deger = apiTest('Alınan ürünler id değerine göre get isteği')
        gelen_deger=deger.get_all('api/alinan-urun/urunler').json()
        idDeger=gelen_deger[0].get('id')

        idKontrol_value=deger.get_by_id(f'api/alinan-urun/urunler/{idDeger}')
        assert idKontrol_value.status_code==200,f'Veritabanında veri olmadığı için hata veriyor {idKontrol_value}'