from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.db.models import Sum

class NeredenAlindi(models.Model):
    Satici_ismi=models.CharField(max_length=100,unique=True)
    yetkili_kisi = models.CharField(max_length=50)
    telefon_no = models.CharField(max_length=11)
    mail_adresi = models.EmailField(blank=True, null=True)
    adres = models.TextField(blank=True, null=True)
    ozel_notlar = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.Satici_ismi
    
class AlinanUrun(models.Model):
    isim = models.CharField(max_length=100)  
    birim = models.CharField(
        max_length=20,
        choices=[
            ("adet", "Adet"),
            ("kg", "Kilogram"),
            ("lt", "Litre"),
            ("paket", "Paket"),
        ],
        default="adet"
    )
    birim_fiyat = models.DecimalField(max_digits=10, decimal_places=2, help_text="Birim başına fiyat")
    tarih = models.DateField(auto_now_add=True)
    alinan_yer = models.ForeignKey(NeredenAlindi, on_delete=models.CASCADE, null=True)
    aciklama = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.isim} - {self.birim_fiyat} ₺"


class GunlukSiparisToplam(models.Model):
    tarih=models.DateField(unique=True)
    günlük_toplam=models.DecimalField(max_digits=12,decimal_places=2)
    def __str__(self):
        return f'{self.tarih}:{self.günlük_toplam}'
    

# bu şunu yapıyor Alınan ürünler e bir veri eklendiğinde otomatik çalışsın
# instance değeri yeni eklenen değerin içindeki değer yeni eklenen değerin tarih değerini almak için kullanılır
@receiver(post_save, sender=AlinanUrun)# Alinan ürün eklendiğinde bu fonksyion çalışsın diyoruz
def gunluk_toplam_guncelle(sender, instance, **kwargs):
    bugun_toplam = AlinanUrun.objects.filter(tarih=instance.tarih).aggregate(
        toplam=Sum('toplam_fiyat')
    )['toplam'] or 0

    # Eğer o gün için zaten bir kayıt varsa güncelle, yoksa oluştur
    GunlukSiparisToplam.objects.update_or_create(
        tarih=instance.tarih,
        defaults={'günlük_toplam': bugun_toplam}
    )


class AlinanUrunlerFatura(models.Model):
    urunler = models.ManyToManyField(AlinanUrun)
    fatura_tarih = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Fatura #{self.id} - {self.fatura_tarih.date()}"
    
    @property
    def toplam_tutar(self):
        toplam = 0
        for fu in self.faturaurun_set.all():
            toplam += fu.urun.birim_fiyat * fu.miktar
        return toplam

class FaturaUrun(models.Model):
    fatura = models.ForeignKey(AlinanUrunlerFatura, on_delete=models.CASCADE)
    urun = models.ForeignKey('AlinanUrun', on_delete=models.CASCADE)
    miktar = models.DecimalField(max_digits=8, decimal_places=2, default=1)
    # alinan_yer = models.ForeignKey(NeredenAlindi, on_delete=models.CASCADE)
    # Burası gereksiz zatan alınan ürünler listesinde yazıyor gereksiz

    def __str__(self):
        return f"{self.urun.isim} - {self.miktar} {self.urun.birim}"
