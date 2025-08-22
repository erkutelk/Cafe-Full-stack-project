from django.db import models

class UrunKategori(models.Model):
    kategoriName=models.CharField(max_length=50)
    durum=models.BooleanField(default=True)

    def __str__(self):
        return f'{self.kategoriName},{self.durum}'
class urun(models.Model):
    isim = models.CharField(max_length=100)
    fiyat = models.DecimalField(max_digits=8, decimal_places=2)
    resim = models.ImageField(upload_to='menu_resimleri/', null=True, blank=True) 
    durum = models.BooleanField(default=True)
    kategori = models.ForeignKey(UrunKategori, on_delete=models.CASCADE)
    tarih=models.DateField(auto_now_add=True)
    def __str__(self):
        return self.isim