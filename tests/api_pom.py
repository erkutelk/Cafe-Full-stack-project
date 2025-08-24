import requests
class apiTest:
    def __init__(self,url=None):
        self.url='http://127.0.0.1:8000/'

    def get_all(self,resource):
        """Tüm kaynağı almak için kullanılır"""
        try:
            response=requests.get(f'{self.url}{resource}')
            return response
        except Exception as e:
            return f'Veriler alınırken bir hata meydana geldi{e}'

    def get_by_id(self,resource):
        """Tek bir kaynağı almak için kullanılır"""
        try:
            response=requests.get(f'{self.url}{resource}',timeout=10)
            return response
        except:
            return 'İstenillen id değeri alınırken bir hata meydana geldi'
        
    def create(self, url, data, files=None):
        response = requests.post(url, data=data, files=files)
        try:
            response_data = response.json() # Burası önemli eğer başarılı bir sonuç ekleme işlemi yapılırsa body boş olur bu başarılıdır ama kod tarafı body kısmına baktığı için hata olarak sayar
        except ValueError:
            response_data = {}
        return response
    
    def put(self, url, data, files=None):
        response = requests.put(url=url, data=data, files=files)
        try:
            response_data = response.json()
        except ValueError:
            response_data = {}
        return response
    
    def delete(self,url):
        return requests.delete(url)


