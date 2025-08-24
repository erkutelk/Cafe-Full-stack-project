import pytest
import requests
from tests.api_pom import apiTest
# from api_pom import apiTest

class TestAPI:
    MENU_EKLEME='http://127.0.0.1:8000/api/create/'
    MENU_URUN_GUNCLLEME='http://127.0.0.1:8000/api/update/'
    MENU_URUN_SILME='http://127.0.0.1:8000/api/delete/'

    @pytest.mark.parametrize("url",[
        ('api/list/'),
        ('api/kategori/'),
        ])
    def test_tum_urunler_get(self,url):
        deger=apiTest()
        assert deger.get_all(url).status_code==200,'Hata meydana geldi {url}'

    @pytest.mark.tek_get
    def test_id_get_menude_bulunan_urunu_getirme(self,url='api/menu/'):
        deger=apiTest()
        tum_urunler_json=deger.get_all('api/list/').json()
        gelenIlkDegerID=tum_urunler_json[0].get('id')
        response=deger.get_by_id(f'{url}{gelenIlkDegerID}')
        assert response.status_code==200

    @pytest.mark.parametrize(
        "isim,fiyat,kategori,durum,hata_mesaji",
        [
            (None, None, None, None,'Lütfen 0 dan büyük değer giriniz'),#                       🟥Başarısız
            ("12312", "", 3, False,'İsim alanına sayı giremezsiniz!'),#                         🟥Başarısız
            ("1", "erkut", 1, True,'İsim alanına sayı giremezsiniz!'),#                         🟥Başarısız
            ("erkuteee", "-500", 1, False,'Fiyat negatif olamaz!'),#                            🟥Başarısız
            ("erkuteee", "asdasdasd", 1, True,'Fiyat alanına sadece sayı girilebilir!'),#       🟥Başarısız
            ("erkuteee", "1231", 1, True,None),#                                                🟩Başarılı
        ]
    )
    # Menüde bulunan ürünler
    def test_menuye_urun_ekleme(self, isim, fiyat, kategori, durum, hata_mesaji):
        """Menüde müşterinin görüdğü ürünler"""
        deger=apiTest()
        data = {'isim': isim,'fiyat': fiyat, 'kategori_id': kategori, 'durum': durum}

        files = {"resim": open("C:/Users/erkut/Videos/OneDrive/Resimler/Masaüstü/Erkut_ELİK_Resim.jpg", "rb")}
        response=deger.create(url=self.MENU_EKLEME,data=data,files=files)
        response_data=response.json()


        if hata_mesaji is None:
            assert response.status_code == 201
            assert 'id' in response_data
        else:
            assert response.status_code == 400
            assert response_data.get('hata') == hata_mesaji

    @pytest.mark.guncelleme
    def test_urun_guncelleme(self):
        data = {'isim': 'değer','fiyat': '121','kategori_id': '1','durum': True}

        files = {"resim": open("C:/Users/erkut/Videos/OneDrive/Resimler/Masaüstü/Erkut_ELİK_Resim.jpg", "rb")}
        deger = apiTest()

        response = deger.create(url=self.MENU_EKLEME, data=data, files=files)
        response_data = response.json()

        urun_id = response_data.get("id")

        yeni_data = {'isim': 'güncellenmiş değer','fiyat': '999','kategori_id': '1','durum': False}
        # Resim dosyasını açmadan hata veriyor tekrar açmamız gerek
        files_guncel = {"resim": open("C:/Users/erkut/Videos/OneDrive/Resimler/Masaüstü/Erkut_ELİK_Resim.jpg", "rb")}

        guncelleme = deger.put(f'{self.MENU_URUN_GUNCLLEME}{urun_id}', data=yeni_data, files=files_guncel)
        assert guncelleme.status_code == 200
        assert guncelleme.json().get("isim") == "güncellenmiş değer",'Güncellenirken hata meydana geldi'

        
    @pytest.mark.sil
    def test_urun_silme(self):
        deger = apiTest()
        data = {'isim': 'değer','fiyat': '121','kategori_id': '1','durum': True}
        EklenenDeger = deger.create(url=self.MENU_EKLEME, data=data, files=None)
        response_data = EklenenDeger.json()
        EklenenDegerID = response_data.get("id")

        response_delete=deger.delete(f'{self.MENU_URUN_SILME}{EklenenDegerID}')
        assert response_delete.status_code==200,'Hata meydana geldi'
        # JSON içeriğini al ve mesajı yazdır
        response_json = response_delete.json()
        assert response_json.get('mesaj')=='Ürün başarıyla silindi'

        kontrol = deger.get_by_id(f'api/menu/{EklenenDegerID}')
        assert kontrol.status_code == 404, 'Kayıt kontrol edilirken bir hata meydana geldi'

