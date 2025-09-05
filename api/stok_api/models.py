from django.db import models

class Stok_Takip(models.Model):
    Son_Guncelleme = models.DateTimeField(auto_now=True)
    Stok = models.DecimalField(max_digits=12, decimal_places=2)
    Uyari_Stok=models.DecimalField(
        max_digits=12,
        decimal_places=2,
        blank=True,
        null=0,
        default=None,
        help_text='Stok girdiğiniz değerin altına düştüğünde uyarı mesajı verir')
    #Kullanıcı stok kaça düşerse uyarı versin diyoruz

    Menu_Urun_ID = models.ForeignKey("menu_api.urun", on_delete=models.CASCADE)
