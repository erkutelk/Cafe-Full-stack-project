import pytest
import requests
import random
class TestAPI:
    def test_get(self):
        url = 'http://127.0.0.1:8000/api/kategori/'
        response = requests.get(url)
        assert response.status_code == 200, f'Durum Kodu Hatalı {response.status_code}'
        data = response.json()
        assert data is not None #Data değeri boş değilse 


    @pytest.mark.parametrize('kategori,durum,hataMesaji', [
        (f'Deger{random.randint(1,10000)}', True, ''),
        (f'Deger{random.randint(1,10000)}', False, ''),
        ('Deger', False, 'Aynı isime sahip bir kategori mevcut'),           
        ('isim', True, 'Aynı isime sahip bir kategori mevcut'),
        ('masa', True, 'Aynı isime sahip bir kategori mevcut'),
    ])
    def test_ekleme(self, kategori, durum, hataMesaji):
        url = 'http://127.0.0.1:8000/api/kategori/create'
        data = {
            "kategoriName": kategori,
            "durum": durum
        }

        response = requests.post(url, json=data)
        responseData = response.json()

        if hataMesaji:
            assert response.status_code == 400
            assert 'hata' in responseData
            assert hataMesaji in responseData['hata']
        else:
            assert response.status_code == 201, 'Kategori eklenirken hata veriyor'
            assert responseData["kategoriName"] == kategori
            assert responseData["durum"] == durum