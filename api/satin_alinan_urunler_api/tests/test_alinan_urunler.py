import pytest
import requests

class TestAlinanUrunler:
    def test_alinan_urunler_get(self):
        url = 'http://127.0.0.1:8000/api/alinan_urun/urunler'
        response = requests.get(url)
        assert response.status_code == 200, f'Durum Kodu Hatalı {response.status_code}'
        
        data = response.json()
        assert data, "Data boş geldi!"



    def test_id_get(self):
        pay={
            'id': 1, 
            'isim': 'TEst', 
            'miktar': '1.00', 
            'birim': 'adet', 
            'birim_fiyat': '12.00', 
            'toplam_fiyat': '12.00', 
            'tarih': '2025-10-05'
             }
        
        url = 'http://127.0.0.1:8000/api/alinan_urun/urunler/1'
        response = requests.get(url)
        assert response.status_code == 200, f'Durum Kodu Hatalı {response.status_code}'
        
        data = response.json()
        assert pay==data,'Alinan değer uyuşmuyor'
        assert pay['id']==data['id'],'id değeri uyuşmuyor'
        assert pay['isim']==data['isim'],'isim değeri uyuşmuyor'
        assert pay['miktar']==data['miktar'],'miktar değeri uyuşmuyor'
        assert pay['birim']==data['birim'],'birim değeri uyuşmuyor'
        assert pay['birim_fiyat']==data['birim_fiyat'],'birim_fiyat değeri uyuşmuyor'
        assert pay['toplam_fiyat']==data['toplam_fiyat'],'toplam_fiyat değeri uyuşmuyor'
        assert pay['tarih']==data['tarih'],'tarih değeri uyuşmuyor'

        
        assert data, "Data boş geldi!"


    def test_alinanUrunlerDelete(self):
        url = 'http://127.0.0.1:8000/api/alinan_urun/urunler/delete/3'
        response = requests.delete(url)
        assert response.status_code == 200, 'Hata meydana geldi'
