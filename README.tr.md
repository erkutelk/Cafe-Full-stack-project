# Cafe Yönetim Sistemi

[İngilizce](README.md) | [Türkçe](README.tr.md)

Cafe Yönetim Sistemi; ürünler, stok, masalar, siparişler, satın alınan ürünler, tedarikçiler, faturalar, kullanıcılar ve operasyon raporları için geliştirilmiş bir masaüstü uygulaması ile Django REST API'den oluşur.

Masaüstü arayüzü PyQt5 ile geliştirilmiştir ve Django REST API ile HTTP üzerinden iletişim kurar. Backend varsayılan olarak SQLite kullanır; ürün görselleri yerel media klasöründe saklanır.

## Genel Bakış

Proje aşağıdaki café operasyonlarını tek sistemde yönetmeyi amaçlar:

1. Yönetici ve personel kullanıcıları masaüstü giriş ekranından doğrulanır.
2. Menü ürünleri ve kategorileri yönetilir.
3. Ürün stokları oluşturulur ve güncellenir.
4. Masalar ve aktif veya tamamlanmış siparişler takip edilir.
5. Satın alınan ürünler, tedarikçiler ve faturalar kaydedilir.
6. Masa ve sipariş verileri raporlama API'leriyle özetlenir.

Sistem yerel veya dahili ağ kullanımına uygundur. Varsayılan API adresi `http://127.0.0.1:8000` şeklindedir.

## Özellikler

### Kimlik Doğrulama ve Kullanıcılar

- Django kullanıcı kaydı
- JWT erişim ve yenileme tokenları
- Giriş yapan kullanıcı bilgisi
- Yönetici rolüne özel kullanıcı listesi
- `admin` ve `staff` kullanıcı rolleri
- Masaüstü uygulamasında tokenları Windows anahtar deposunda saklamak için `keyring`

### Menü ve Kategoriler

- Menü ürünleri ekleme, listeleme, arama, güncelleme ve silme
- Kategori ekleme, listeleme, güncelleme ve silme
- Aktif veya pasif kategorileri filtreleme
- Ürünü bir kategoriye bağlama
- Ürün görseli saklama
- Aktif, pasif ve toplam ürün sayılarını görüntüleme
- Yeni menü ürünü oluşturulduğunda stok kaydı oluşturma

### Stok

- Tüm stok kayıtlarını listeleme
- Stok ve uyarı miktarlarını güncelleme
- Stok kaydını kimlik ile getirme
- Uyarı stok seviyesinin altındaki kayıtları listeleme
- Beş birimin altındaki stokları listeleme
- Stoğu tükenen ürünleri listeleme
- Masaüstü stok ekranından Excel veya XML dışa aktarımı

### Masalar ve Siparişler

- Masa oluşturma, listeleme, getirme, güncelleme ve silme
- Bir masaya aktif sipariş oluşturma
- Sipariş kalemi ekleme
- Ürün eklemeden önce stok miktarını kontrol etme
- Sipariş sırasında stoktan düşme
- Aynı siparişte tekrar eden ürünü birleştirme
- Siparişi tamamlayarak masayı boşaltma
- Aktif ve tamamlanmış siparişleri listeleme

### Satın Alınan Ürünler ve Tedarikçiler

- Satın alınan ürün ekleme, listeleme, güncelleme ve silme
- Tedarikçi bilgilerini kaydetme
- Tedarikçi ekleme, listeleme, güncelleme ve silme
- Günlük satın alma harcama özetleri
- Fatura oluşturma, listeleme, arama ve görüntüleme

### Raporlar

- Masa sayısı ve durumlarını listeleme
- En çok ve en az sipariş verilen günleri belirleme
- En çok kullanılan masayı belirleme
- Günlük ortalama müşteri sayısını hesaplama
- Tamamlanmış siparişlerde ürün adet toplamlarını getirme

## Kullanılan Teknolojiler

### Backend

- Python
- Django
- Django REST Framework
- Simple JWT
- SQLite
- Görseller için Pillow

### Frontend

- PyQt5
- PyQt `.ui` dosyaları
- HTTP istemcisi olarak `requests`
- Windows token saklama için `keyring`
- Stok dışa aktarımı için Pandas
- Excel dışa aktarımı için OpenPyXL

### Testler

- Django `TestCase` sınıfları
- Pytest
- `requests` kullanan canlı HTTP API testleri

## Kurulum

### 1. Projeyi klonlayın

```powershell
git clone https://github.com/erkutelk/Cafe-Full-stack-project.git
cd Cafe-Full-stack-project
```

### 2. Sanal ortam oluşturun

```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Paketleri yükleyin

Projede henüz `requirements.txt` bulunmamaktadır:

```powershell
py -3 -m pip install Django djangorestframework djangorestframework-simplejwt PyQt5 requests keyring pandas pillow openpyxl pytest
```

### 4. Veritabanını hazırlayın

```powershell
cd api
py -3 manage.py migrate
```

Varsayılan veritabanı `api/db.sqlite3` dosyasıdır. Bu dosya Git tarafından yok sayılır.

Yönetici kullanıcı oluşturmak için:

```powershell
py -3 manage.py createsuperuser
```

## Uygulamayı Çalıştırma

Backend ve frontend ayrı işlemlerdir.

### Backend

```powershell
cd api
py -3 manage.py runserver
```

API adresi:

```text
http://127.0.0.1:8000
```

Django yönetim adresi:

```text
http://127.0.0.1:8000/admin/
```

### Masaüstü frontend

```powershell
cd frontend
py -3 page/_login_register/kullanici_giris_contact.py
```

Doğrudan demo uygulama kabuğunu açmak için:

```powershell
cd frontend
py -3 app.py
```

## API Endpointleri

### Kimlik Doğrulama

| Metot | Endpoint | Açıklama |
|---|---|---|
| POST | `/users/register/` | Yeni kullanıcı kaydı |
| POST | `/users/login/` | Erişim ve yenileme tokenı alır |
| POST | `/users/refresh/` | Erişim tokenını yeniler |
| GET | `/users/me/` | Giriş yapan kullanıcıyı getirir |
| GET | `/users/all/` | Kullanıcıları listeler; yönetici yetkisi gerekir |

### Menü ve Kategoriler

| Metot | Endpoint | Açıklama |
|---|---|---|
| GET | `/api/list/` | Menü ürünlerini listeler |
| POST | `/api/create/` | Menü ürünü oluşturur |
| GET | `/api/menu-dashboard/` | Menü özet sayılarını döndürür |
| GET | `/api/menu/<id>` | Ürün getirir |
| PUT | `/api/update/<id>` | Ürün günceller |
| DELETE | `/api/delete/<id>` | Ürün siler |
| GET | `/api/search/<text>` | Ürün adına veya fiyatına göre arama |
| GET | `/api/kategori/` | Kategorileri listeler |
| POST | `/api/kategori/create` | Yeni kategori oluşturur |
| PUT | `/api/kategori/update/<id>` | Kategori günceller |
| DELETE | `/api/kategori/delete/<id>` | Kategori siler |

### Masalar ve Siparişler

| Metot | Endpoint | Açıklama |
|---|---|---|
| GET | `/api/siparis-olusturma/masa-list/` | Masaları listeler |
| POST | `/api/siparis-olusturma/masa-olustur/` | Masa oluşturur |
| GET | `/api/siparis-olusturma/masa/<id>` | Masa getirir |
| PUT | `/api/siparis-olusturma/masa-update/<id>` | Masa günceller |
| DELETE | `/api/siparis-olusturma/masa-sil/<id>` | Masa siler |
| POST | `/api/siparis-olusturma/siparis-olustur/siparis-create` | Sipariş oluşturur |
| POST | `/api/siparis-olusturma/siparis-kalemi/create` | Sipariş kalemi ekler |
| GET | `/api/siparis-olusturma/siparis/<id>` | Masanın aktif siparişlerini getirir |
| POST | `/api/siparis-olusturma/siparis-kapat/<id>` | Siparişi tamamlar |
| GET | `/api/siparis-olusturma/tamamlanan-siparisler` | Tamamlanan siparişleri listeler |

### Stok

| Metot | Endpoint | Açıklama |
|---|---|---|
| GET | `/stok/` | Tüm stok kayıtları |
| GET | `/stok-get/<id>` | Stok kaydı getirir |
| PUT | `/stok-guncelle/<id>` | Stok günceller |
| GET | `/stok-tukenmeye-yakin/` | Uyarı seviyesindeki stoklar |
| GET | `/stok-besten-dusuk/` | Beş birimin altındaki stoklar |
| GET | `/stok-biten-urunler/` | Stoğu biten ürünler |

### Satın Alınan Ürünler, Tedarikçiler ve Faturalar

| Metot | Endpoint | Açıklama |
|---|---|---|
| GET | `/api/alinan-urun/urunler` | Satın alınan ürünleri listeler |
| POST | `/api/alinan-urun/urunler/create` | Ürün ekler |
| PUT | `/api/alinan-urun/urunler/update/<id>` | Ürün günceller |
| DELETE | `/api/alinan-urun/urunler/delete/<id>` | Ürün siler |
| GET | `/api/alinan-urun/list` | Tedarikçiler |
| POST | `/api/alinan-urun/create` | Tedarikçi ekler |
| PUT | `/api/alinan-urun/guncelle/<id>` | Tedarikçi günceller |
| DELETE | `/api/alinan-urun/delete/<id>` | Tedarikçi siler |
| POST | `/api/alinan-urun/fatura` | Fatura oluşturur |
| GET | `/api/alinan-urun/tum-faturalar` | Tüm faturalar |
| GET | `/api/alinan-urun/fatura/<id>` | Fatura getirir |

### Raporlar

| Metot | Endpoint | Açıklama |
|---|---|---|
| GET | `/masa-sayisi/` | Masa verileri |
| GET | `/siparisler/` | En çok ve en az sipariş verilen günler |
| GET | `/en-cok-siparis-verilen-masa/` | En çok kullanılan masa |
| GET | `/ortalama-gelen-musteri-sayisi/` | Günlük ortalama müşteri sayısı |
| GET | `/en-cok-siparis-edilen-urun` | Ürün adet toplamları |

## Testler

Django test dosyaları ve pytest HTTP entegrasyon testleri vardır.

Django testlerini çalıştırmak için:

```powershell
cd api
py -3 manage.py test
```

HTTP entegrasyon testleri backend çalışırken proje kökünden çalıştırılabilir:

```powershell
py -3 -m pytest tests
```

Mevcut testler geliştirilme aşamasındadır ve bazıları sabit kullanıcı verisi, sunucudaki kayıtları veya belirli yerel dosya yollarını kullanabilir.

## Ekran Görüntüleri

Aşağıdaki ekran görüntülerinde masaüstü uygulamasının mevcut ekranları ve diyalogları gösterilmektedir.

| Kategori Yönetimi | Stok Yönetimi |
|---|---|
| ![Kategori yönetimi](screenshots/01-category-management.png) | ![Stok yönetimi](screenshots/02-stock-management.png) |

| Stok Listesi | Ürün Ekleme |
|---|---|
| ![Stok listesi](screenshots/03-stock-list.png) | ![Ürün ekleme diyalogu](screenshots/04-add-product.png) |

| Satın Alınan Ürünler | Satın Alma Görünümü |
|---|---|
| ![Satın alınan ürünler](screenshots/05-purchased-products.png) | ![Satın alma görünümü](screenshots/06-purchased-products.png) |

| Kategori Ekranı | Fatura Detayı |
|---|---|
| ![Kategori ekranı](screenshots/07-category-management.png) | ![Fatura detayı](screenshots/08-invoice-detail.png) |

| Önceki Siparişler | Ürün Girişi |
|---|---|
| ![Önceki siparişler](screenshots/09-previous-orders.png) | ![Ürün girişi diyalogu](screenshots/10-add-product.png) |

| Kullanıcı Oluşturma | Masa Yönetimi |
|---|---|
| ![Kullanıcı oluşturma](screenshots/11-create-user.png) | ![Masa yönetimi](screenshots/12-table-management.png) |

| Satın Alınan Ürün Ekleme |
|---|
| ![Satın alınan ürün ekleme](screenshots/13-add-purchased-product.png) |

