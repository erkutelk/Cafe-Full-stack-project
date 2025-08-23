import pytest
from tests.api_pom import apiTest
# from api_pom import apiTest

class TestAPI:
    SATIN_ALINAN_URUN_EKLEME = 'http://127.0.0.1:8000/api/alinan-urun/urunler/create'
<<<<<<< HEAD
    SATIN_ALINAN_URUN_SILME='http://127.0.0.1:8000/api/alinan-urun/urunler/delete/'
    SATIN_ALINAN_URUN_GUNCELLEME='http://127.0.0.1:8000/api/alinan-urun/urunler/update/'

    @pytest.mark.parametrize('isim,miktar,birim,birim_fiyat,alinan_yer_id,aciklama,hata', [                                              #🟥Başarısız
        (None, 1, 'adet', '121', '1', 'Deneme Text',{'isim': ['This field is required.']}),                                              #🟥Başarısız
        ('Kahve', None, 'adet', '121', '1', 'Deneme Text',{'miktar': ['This field is required.']}),                                      #🟥Başarısız
        ('Kahve', '1', 'sdsd', '121', '1', 'Deneme Text', {'birim': ['Lütfen geçerli bir birim girin. Örnek: adet, kg, lt, paket']}),    #🟥Başarısız
        ('Kahve', '1', None, '121', '1', 'Deneme Text', {'birim': ['This field is required.']}),                                         #🟥Başarısız
        ('Kahve', '1', 'adet', None, '1', 'Deneme Text',{'birim_fiyat': ['This field is required.']}),                                   #🟩Başarılı
        ('Kahve', '1', 'adet', '121', None, 'Deneme Text',{'alinan_yer_id': ['This field is required.']}),                               #🟩Başarılı
        ('Kahve', '1', 'adet', '121', '1', 'Deneme Text', None),                                                            
        ('Kahve', '121', 'adet', '121', '1', 'Deneme Text', None),                                                                      
        ('😎😎😎😎', '121', 'adet', '121', '1', '😎😎😎😎', None),                                                                      
    ])
    @pytest.mark.create
    def test_alinan_urun_ekleme(self, isim, miktar, birim, birim_fiyat, alinan_yer_id, aciklama, hata):
        data = {"isim": isim,"miktar": miktar,"birim": birim,"birim_fiyat": birim_fiyat,"alinan_yer_id": alinan_yer_id,"aciklama": aciklama,}

        deger = apiTest('Alınan ürünler Post isteği')
        response = deger.create(url=self.SATIN_ALINAN_URUN_EKLEME, data=data, files=None)
        response_json = response.json() if response.content else {}

        if hata:
            assert response_json == hata, f'Hata {response_json} Beklenen: {hata}'
        else:
            assert response.status_code in [200, 201], f'Hata {response.text} Beklenen status: 200 veya 201'


    @pytest.mark.get_all
=======

    @pytest.mark.parametrize('isim,miktar,birim,birim_fiyat,alinan_yer_id,aciklama,hata', [
        ('Kahve', None, 'adet', '121', '1', 'Deneme Text', 'This field is required.'),          #🟩Başarılı
        ('Kahve', '1', None, '121', '1', 'Deneme Text', 'This field is required.'),             #🟥Başarısız
        ('Kahve', '1', 'adet', None, '1', 'Deneme Text', 'This field is required.'),            #🟩Başarılı
        ('Kahve', '1', 'adet', '121', None, 'Deneme Text', 'This field is required.'),          #🟩Başarılı
        ('Kahve', '1', 'adet', '121', '1', None, 'This field is required.'),                    #🟥Başarısız
        ('Kahve', '121', 'adet', '121', '1', 'Deneme Text', None),                              #🟥Başarısız
    ])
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
        response = deger.create(
            url=self.SATIN_ALINAN_URUN_EKLEME,
            data=data
        )
        response_data = response.json() if response.content else {}

        if hata:# Eğer gönderdiğim yerde hata parametresi varsa
            assert response.status_code == 400 # ve gelen değer başarısız ise
            assert any(
                hata in err for errs in response_data.values() for err in errs
            ), f"Beklenen hata bulunamadı: {hata} - Gelen: {response_data}"
        else:
            assert response.status_code == 201
            print('Gelen değer',response_data)
            assert "id" in response_data, f"Response beklenen formatta değil: {response_data}"

    
>>>>>>> 4f6034d (test_api_urun|  get,post,put,delete testleri yazıldı)
    def test_tum_urunler_get(self,url='api/alinan-urun/urunler'):
        deger=apiTest('Alınan ürünler tüm ürünleri getirme get isteği')
        assert deger.get_all(url).status_code==200,'Hata meydana geldi {url}'

<<<<<<< HEAD
    @pytest.mark.check
    def test_eklenen_son_kayit_listede_gözükme_kontrolu(self,url='http://127.0.0.1:8000/api/alinan-urun/urunler'):
        deger = apiTest('Alınan ürünler id değerine göre get isteği')
        data = {"isim": 'Kahve',"miktar": '121',"birim": 'adet',"birim_fiyat": '121',"alinan_yer_id": '1',"aciklama": 'Deneme Text',}
        

        response = deger.create(url=self.SATIN_ALINAN_URUN_EKLEME, data=data, files=None)
        response_json = response.json()
        eklenenSonKayit=response_json.get('id')


        tum_satin_alinan_veriler = deger.get_by_id(f'api/alinan-urun/urunler/{eklenenSonKayit}')
        SonSatinAlinanUrunID = tum_satin_alinan_veriler.json()

        assert response_json.get('id')==SonSatinAlinanUrunID.get('id'),'🟥id değeri farklı hata meydana geldi'
        assert response_json.get('isim')==SonSatinAlinanUrunID.get('isim'),'🟥isim değeri farklı hata meydana geldi'
        assert response_json.get('miktar')==SonSatinAlinanUrunID.get('miktar'),'🟥miktar değeri farklı hata meydana geldi'
        assert response_json.get('birim')==SonSatinAlinanUrunID.get('birim'),'🟥birim değeri farklı hata meydana geldi'
        assert response_json.get('birim_fiyat')==SonSatinAlinanUrunID.get('birim_fiyat'),'🟥birim_fiyat değeri farklı hata meydana geldi'
        assert response_json.get('alinan_yer_id')==SonSatinAlinanUrunID.get('alinan_yer_id'),'🟥alinan_yer_id değeri farklı hata meydana geldi'
        assert response_json.get('aciklama')==SonSatinAlinanUrunID.get('aciklama'),'🟥aciklama değeri farklı hata meydana geldi'

    @pytest.mark.delete
    def test_urun_silme(self):
        deger = apiTest('Alınan ürünler id değerine göre get isteği')
        data = {"isim": 'naberrer',"miktar": '121',"birim": 'adet',"birim_fiyat": '121',"alinan_yer_id": '1',"aciklama": 'Deneme Text',}
        
        response = deger.create(url=self.SATIN_ALINAN_URUN_EKLEME, data=data, files=None)
        response_json = response.json()
        eklenenSonKayit=response_json.get('id')

        response_delete=deger.delete(f'{self.SATIN_ALINAN_URUN_SILME}{eklenenSonKayit}')
        assert response_delete.status_code==200,'Hata meydana geldi'

    @pytest.mark.update
    def test_satin_alinan_urun_guncelleme(self):
        data = {"isim": 'Kahve',"miktar": '121',"birim": 'adet',"birim_fiyat": '121',"alinan_yer_id": '1',"aciklama": 'Deneme Text',}

        deger = apiTest()

        response = deger.create(url=self.SATIN_ALINAN_URUN_EKLEME, data=data, files=None)
        response_data = response.json()
        urun_id = response_data.get("id")

        yeni_data = {"isim": 'güncell',"miktar": '121',"birim": 'adet',"birim_fiyat": '121',"alinan_yer_id": '1',"aciklama": 'Deneme Text',}

        guncelleme = deger.put(f'{self.SATIN_ALINAN_URUN_GUNCELLEME}{urun_id}', data=yeni_data, files=None)
        Guncelleme_json=guncelleme.json()
        assert guncelleme.status_code == 200
        assert Guncelleme_json.get('isim') ==yeni_data['isim'],'🟥isim değeri güncellenirken hata meydana geldi'
        assert float(Guncelleme_json.get('miktar')) == float(yeni_data['miktar'])
        assert Guncelleme_json.get('birim') ==yeni_data['birim'],'🟥birim değeri güncellenirken hata meydana geldi'
        assert float(Guncelleme_json.get('birim_fiyat')) ==float(yeni_data['birim_fiyat']),'🟥birim_fiyat değeri güncellenirken hata meydana geldi'
        assert str(Guncelleme_json.get('alinan_yer', {}).get('id')) == yeni_data['alinan_yer_id'], '🟥alinan_yer_id değeri güncellenirken hata meydana geldi'
        # Alinan yer içinde farklı bir dicit olduğu için alinan_yer içinden alsın ama hata vermesmesi için boş bir değer yaptık
        assert Guncelleme_json.get('aciklama') ==yeni_data['aciklama'],'🟥aciklama değeri güncellenirken hata meydana geldi'
=======

    def test_id_get(self,url='api/alinan-urun/urunler/1'):
        deger=apiTest('Alınan ürünler id değerine göre get isteği')
        assert deger.get_by_id(url).status_code==200,'Hata meydana geldi {url}'
>>>>>>> 4f6034d (test_api_urun|  get,post,put,delete testleri yazıldı)
