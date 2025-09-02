from django.db import models
from django.utils import timezone
from menu_api.models import urun

class Masa_model(models.Model):
    masaNumarası=models.IntegerField(unique=True)
    durum=models.BooleanField(default=True)


class Siparis_model(models.Model):
    masa = models.ForeignKey(Masa_model, on_delete=models.CASCADE)
    tarih = models.DateTimeField(default=timezone.now)
    tamamlandi=models.BooleanField(default=False)
    siparisKapatildi = models.DateTimeField(null=True)


class SiparisKalemi_model(models.Model):
    siparis=models.ForeignKey(Siparis_model,on_delete=models.CASCADE,related_name='kalemler')
    urun=models.ForeignKey(urun,on_delete=models.CASCADE)
    adet=models.PositiveIntegerField(default=1)
    notlar=models.TextField(blank=True,null=True)
