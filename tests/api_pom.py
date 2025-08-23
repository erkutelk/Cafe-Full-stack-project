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
        
    def create(self,url,data,files=None):
        response = requests.post(url, data=data, files=files)
        response_data = response.json()
        return response
    
    def put(self,url,data,files=None):
        response=requests.put(url=url,data=data,files=files)
        response_data=response.json()
        return response
    
    def delete(self,url):
        return requests.delete(url)


