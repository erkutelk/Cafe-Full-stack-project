import requests
class apiTest:
    def __init__(self,url=None):
        print(url)
        self.url='http://127.0.0.1:8000'

    def get_all(self,resource):
        """Tüm kaynağı almak için kullanılır"""
        try:
            response=requests.get(f'{self.url}{resource}')
            return response.json()
        except:
            return 'Veriler alınırken bir hata meydana geldi'

    def get_by_id(self,resource):
        """Tek bir kaynağı almak için kullanılır"""
        try:
            response=requests.get(f'{self.url}{resource}',timeout=10)
            return response.json()
        except:
            return 'İstenillen id değeri alınırken bir hata meydana geldi'


# urunler=apiTest('URUNLER')

# tum_veriler=urunler.get_all(resource='api/alinan-urun/urunler')
# print(tum_veriler)

# urun=urunler.get_by_id(resource='api/menu/1')
# print(urun)
