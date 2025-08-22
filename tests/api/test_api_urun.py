import pytest
import requests
from tests.api_pom import apiTest
class TestAPI:
    @pytest.mark.parametrize("url",[
        ('api/list/'),
        ('api/kategori/'),
        ('api/alinan-urun/urunler'),
        ('api/alinan-urun/urunler/gunluk-toplam-fatura'),
        ('api/alinan-urun/urunler/alinanyer/list'),
        ])
    
    def test_tum_urunler_get(self,url):
        deger=apiTest()
        assert deger.get_all(url).status_code==200,'Hata meydana geldi {url}'


    @pytest.mark.parametrize("url",[
        ('api/menu/1'),
        ('api/alinan-urun/urunler/1')
        ])
    
    def test_id_get(self,url):
        deger=apiTest()
        assert deger.get_by_id(f'{url}')==200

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
    def test_post(self, isim, fiyat, kategori, durum, hata_mesaji):
        """Menüde müşterinin görüdğü ürünler"""
        url = 'http://127.0.0.1:8000/api/create/'
        data = {'isim': isim,
                'fiyat': fiyat, 
                'kategori_id': kategori, 
                'durum': durum}

        files = {
            "resim": open("C:/Users/erkut/Videos/OneDrive/Resimler/Masaüstü/Erkut_ELİK_Resim.jpg", "rb")
        }
        response = requests.post(url, data=data, files=files)
        response_data = response.json()

        if hata_mesaji is None:
            assert response.status_code == 201
            assert 'id' in response_data
        else:
            assert response.status_code == 400
            assert response_data.get('hata') == hata_mesaji

