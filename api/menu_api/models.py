from django.db import models
from stok_api.models import Stok_Takip
from django.db.models.signals import post_save
from django.dispatch import receiver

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
    


@receiver(post_save, sender=urun)
def stok_kaydi_olustur(sender, instance, created, **kwargs):
    """Yeni bir menü ürünü eklendiğinde stok veritabanına veri oluşturuyor"""
    if created:
        Stok_Takip.objects.create(Menu_Urun_ID=instance, Stok=0)
