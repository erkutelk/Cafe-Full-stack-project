import pytest
import requests

class TestAPI:
    def test_get(self):
        url = 'http://127.0.0.1:8000/api/list/'
        response = requests.get(url)
        assert response.status_code == 200, f'Durum Kodu Hatalı {response.status_code}'
        data = response.json()
        assert data is not None #Data değeri boş değilse 

    @pytest.mark.parametrize(
        "isim,fiyat,kategori,durum,hata_mesaji",
        [
            ("erkut", "1231", 1, True,None),
            (None, None, None, None,'Lütfen 0 dan büyük değer giriniz'),
            ("12312", "", 3, False,'İsim alanına sayı giremezsiniz!'),
            ("1", "erkut", 1, True,'İsim alanına sayı giremezsiniz!'),
            ("erkut", "1231", 1, True,None),
            ("erkuteee", "1", 1, False,None),
            ("erkuteee", "-500", 1, False,'Fiyat negatif olamaz!'),
            ("erkuteee", "asdasdasd", 1, True,'Fiyat alanına sadece sayı girilebilir!'),
        ]
    )
    def test_post(self, isim, fiyat, kategori, durum, hata_mesaji):
        url = 'http://127.0.0.1:8000/api/create/'
        data = {'isim': isim,
                 'fiyat': fiyat, 
                 'kategori': kategori, 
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

    def test_get_id(self):
        url = 'http://127.0.0.1:8000/api/menu/1'
        response=requests.get(url)
        data=response.json()
        # assert data.status_code==200
        assert response.status_code==200,'Hata meydana geldi http://127.0.0.1:8000/api/menu/1'
