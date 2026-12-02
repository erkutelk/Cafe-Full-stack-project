# Cafe Management System

[English](README.md) | [Turkish](README.tr.md)

Cafe Management System is a desktop application and Django REST backend for managing cafe products, stock, tables, orders, purchased products, suppliers, invoices, users, and operational reports.

The desktop frontend is developed with PyQt5 and communicates with the Django REST API over HTTP. The backend uses SQLite by default and stores menu images in the local media directory.

## Overview

The project provides an end-to-end cafe operations workflow:

1. Administrators and staff authenticate through the desktop login screen.
2. Menu products and categories are managed through the frontend.
3. Product stock records are created and updated.
4. Tables and active/completed orders are maintained.
5. Purchased products, suppliers, and invoices are recorded.
6. Reporting endpoints summarize table and order activity.

The system is intended for local or internal network use. The default API address is `http://127.0.0.1:8000`.

## Features

### Authentication and Users

- Django user registration and JWT login
- Access and refresh tokens
- Current authenticated user endpoint
- Admin-only user list
- Admin and staff role values
- Windows credential storage for the desktop application's access and refresh tokens through `keyring`

### Menu and Categories

- Create, list, search, update, and delete menu products
- Create, list, update, and delete categories
- Filter categories by active or passive status
- Assign a product to a category
- Store product images
- View menu totals and active/passive product counts
- Automatically create a stock record when a menu product is created

### Stock

- List all stock records
- Update stock and warning quantities
- Get a stock record by ID
- List records below their warning stock level
- List records below five units
- List out-of-stock records
- Export stock data to Excel or XML through the desktop stock screen

### Tables and Orders

- Create, list, get, update, and delete tables
- Create an active order for a table
- Create order items
- Check available stock before adding an order item
- Reduce stock when an order item is added
- Merge repeated order items in the same order
- Complete an order and release the table
- List active and completed orders

### Purchased Products and Suppliers

- Create, list, update, and delete purchased products
- Record supplier information
- Create and list supplier records
- Update and delete supplier records
- Track purchased product expenditure summaries
- Create, list, search, and open purchase invoices

### Reports

- List table count/status data
- Determine the most and least frequent order days
- Determine the most frequently used table
- Calculate daily customer averages
- Return the quantity totals for frequently ordered products

## Technologies Used

### Backend

- Python
- Django
- Django REST Framework
- Simple JWT
- SQLite
- Pillow for Django image fields

### Frontend

- PyQt5
- PyQt `.ui` files
- `requests` HTTP client
- `keyring` credential storage
- Pandas for stock exports
- OpenPyXL support is required for the Excel export implementation

### Testing

- Python `unittest`/Django test classes
- Pytest
- Live HTTP API test files using `requests`

## Project Structure

```text
Cafe-Projects/
|-- api/
|   |-- manage.py
|   |-- db.sqlite3
|   |-- api/
|   |   |-- settings.py
|   |   |-- urls.py
|   |   |-- wsgi.py
|   |   `-- asgi.py
|   |-- menu_api/
|   |-- masa_api/
|   |-- satin_alinan_urunler_api/
|   |-- stok_api/
|   |-- raporlar_api/
|   |-- users/
|   `-- menu_resimleri/
|-- frontend/
|   |-- app.py
|   |-- main.py
|   |-- main.ui
|   |-- theme.py
|   |-- langue/
|   `-- page/
|       |-- _alinan_urunler/
|       |-- _faturalar/
|       |-- _kullanici_olustur/
|       |-- _login_register/
|       |-- _masalar/
|       |-- _menu/
|       |-- _menu_kategori/
|       |-- _menu_stok/
|       |-- _onceki_siparisler/
|       |-- _siparis/
|       |-- _tedarikciler/
|       `-- _tum_kullanicilar/
|-- tests/
|   |-- api_pom.py
|   `-- api/
|-- .gitignore
`-- README.md
```

Important modules:

- `api/api/urls.py`: Root API routing configuration.
- `api/*/models.py`: Django database models.
- `api/*/serializer.py`: REST serializers.
- `api/*/views.py`: API endpoint implementations.
- `api/*/urls.py`: Module-specific API routes.
- `frontend/app.py`: Desktop application shell and navigation.
- `frontend/theme.py`: Shared frontend visual theme.
- `frontend/page/`: Screens and page-specific services.
- `tests/api/`: HTTP integration tests.

## Installation

### 1. Clone the repository

```powershell
git clone https://github.com/erkutelk/Cafe-Full-stack-project.git
cd Cafe-Full-stack-project
```

### 2. Create a virtual environment

```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks virtual environment activation, enable script execution for the current PowerShell session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

### 3. Install the required packages

There is currently no `requirements.txt` file in the repository. Install the packages used by the backend and frontend:

```powershell
py -3 -m pip install Django djangorestframework djangorestframework-simplejwt PyQt5 requests keyring pandas pillow openpyxl pytest
```

### 4. Configure the environment

The current project does not load environment variables from a `.env` file. The following values are currently defined directly in `api/api/settings.py`:

- SQLite database path
- Django `SECRET_KEY`
- `DEBUG=True`
- `ALLOWED_HOSTS=[]`
- `Europe/Istanbul` time zone

For local development, no additional environment variable is required.

Before publishing or deploying the project, move `SECRET_KEY` and deployment-specific settings out of `settings.py` and into environment variables or a secure settings module.

### 5. Apply database migrations

```powershell
cd api
py -3 manage.py migrate
```

The application uses `api/db.sqlite3` by default. The database file is ignored by Git and should not be committed.

To create an administrator account:

```powershell
py -3 manage.py createsuperuser
```

## Running the Application

The backend and frontend run as separate processes.

### Start the backend

```powershell
cd api
py -3 manage.py runserver
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Django administration will be available at:

```text
http://127.0.0.1:8000/admin/
```

### Start the desktop frontend

Open a second PowerShell window:

```powershell
cd frontend
py -3 page/_login_register/kullanici_giris_contact.py
```

A demo application shell can also be started directly:

```powershell
cd frontend
py -3 app.py
```

Both frontend entry points expect the Django API to be running on `127.0.0.1:8000`.

## API Documentation

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/users/register/` | Register a new user |
| POST | `/users/login/` | Obtain an access and refresh token |
| POST | `/users/refresh/` | Refresh an access token |
| GET | `/users/me/` | Get the authenticated user's information; authentication required |
| GET | `/users/all/` | List users; admin role required |

### Menu Products

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/list/` | List menu products |
| POST | `/api/create/` | Create a menu product |
| GET | `/api/menu-dashboard/` | Get menu totals and active/passive product counts |
| GET | `/api/menu/<id>` | Get a menu product |
| PUT | `/api/update/<id>` | Update a menu product |
| DELETE | `/api/delete/<id>` | Delete a menu product |
| GET | `/api/search/<text>` | Search menu products by name or price |

### Categories

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/kategori/` | List categories; optional `durum=aktif` or `durum=pasif` query parameter |
| GET | `/api/kategori/<id>` | Get a category |
| POST | `/api/kategori/create` | Create a category |
| PUT | `/api/kategori/update/<id>` | Update a category |
| DELETE | `/api/kategori/delete/<id>` | Delete a category |

### Tables and Orders

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/siparis-olusturma/masa-list/` | List tables |
| POST | `/api/siparis-olusturma/masa-olustur/` | Create a table |
| GET | `/api/siparis-olusturma/masa/<id>` | Get a table |
| PUT | `/api/siparis-olusturma/masa-update/<id>` | Update a table |
| DELETE | `/api/siparis-olusturma/masa-sil/<id>` | Delete a table |
| POST | `/api/siparis-olusturma/siparis-olustur/siparis-create` | Create an order |
| POST | `/api/siparis-olusturma/siparis-kalemi/create` | Create or increase an order item |
| GET | `/api/siparis-olusturma/siparis-kalemi/list` | List all orders |
| GET | `/api/siparis-olusturma/siparis/<id>` | List active orders for a table |
| POST | `/api/siparis-olusturma/siparis-kapat/<id>` | Complete an active table order |
| GET | `/api/siparis-olusturma/tamamlanan-siparisler` | List completed orders |

### Stock

| Method | Endpoint | Description |
|---|---|---|
| GET | `/stok/` | List all stock records |
| GET | `/stok-get/<id>` | Get a stock record |
| PUT | `/stok-guncelle/<id>` | Update a stock record |
| GET | `/stok-tukenmeye-yakin/` | List stock records below their warning quantity |
| GET | `/stok-besten-dusuk/` | List stock records below five units |
| GET | `/stok-biten-urunler/` | List out-of-stock records |

### Purchased Products and Suppliers

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/alinan-urun/urunler` | List purchased products |
| GET | `/api/alinan-urun/urunler/<id>` | Get a purchased product |
| POST | `/api/alinan-urun/urunler/create` | Create a purchased product |
| PUT | `/api/alinan-urun/urunler/update/<id>` | Update a purchased product |
| DELETE | `/api/alinan-urun/urunler/delete/<id>` | Delete a purchased product |
| GET | `/api/alinan-urun/urunler/gunluk-toplam-fatura` | List recorded daily purchase totals |
| GET | `/api/alinan-urun/list` | List suppliers |
| POST | `/api/alinan-urun/create` | Create a supplier |
| PUT | `/api/alinan-urun/guncelle/<id>` | Update a supplier |
| DELETE | `/api/alinan-urun/delete/<id>` | Delete a supplier |
| GET | `/api/alinan-urun/tedarikci/<id>` | Get a supplier |

### Invoices

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/alinan-urun/fatura` | Create an invoice from purchased product IDs and quantities |
| GET | `/api/alinan-urun/tum-faturalar` | List invoices |
| GET | `/api/alinan-urun/fatura/<id>` | Get an invoice |
| GET | `/api/alinan-urun/fatura-ara/?id=<id>&tarih=<date>` | Search invoices by ID or date |

### Reports

| Method | Endpoint | Description |
|---|---|---|
| GET | `/masa-sayisi/` | List tables and support an optional `durum=true` or `durum=false` query parameter |
| GET | `/siparisler/` | Return the most and least frequent completed order days |
| GET | `/en-cok-siparis-verilen-masa/` | Return the most frequently used table |
| GET | `/ortalama-gelen-musteri-sayisi/` | Return average customer counts by date |
| GET | `/en-cok-siparis-edilen-urun` | Return product quantity totals for completed orders |

## Database Structure

SQLite is configured at `api/db.sqlite3`.

### `UrunKategori`

- `id`
- `kategoriName`
- `durum`

One category can have multiple menu products.

### `urun`

- `id`
- `isim`
- `fiyat`
- `resim`
- `durum`
- `kategori`
- `tarih`

`urun.kategori` is a foreign key to `UrunKategori`. When a menu product is created, a `Stok_Takip` record is also created with zero stock.

### `Stok_Takip`

- `id`
- `Son_Guncelleme`
- `Stok`
- `Uyari_Stok`
- `Menu_Urun_ID`

`Stok_Takip.Menu_Urun_ID` is a foreign key to `urun`.

### `Masa_model`

- `id`
- `masaNumarası`
- `durum`

### `Siparis_model`

- `id`
- `masa`
- `tarih`
- `tamamlandi`
- `siparisKapatildi`

`Siparis_model.masa` is a foreign key to `Masa_model`.

### `SiparisKalemi_model`

- `id`
- `siparis`
- `urun`
- `adet`
- `notlar`

Each order item belongs to an order and references a menu product.

### `NeredenAlindi`

- `id`
- `Satici_ismi`
- `yetkili_kisi`
- `telefon_no`
- `mail_adresi`
- `adres`
- `ozel_notlar`

### `AlinanUrun`

- `id`
- `isim`
- `birim`
- `birim_fiyat`
- `tarih`
- `alinan_yer`
- `aciklama`

`AlinanUrun.alinan_yer` is a foreign key to `NeredenAlindi`.

### `GunlukSiparisToplam`

- `id`
- `tarih`
- `günlük_toplam`

### `AlinanUrunlerFatura`

- `id`
- `urunler`
- `fatura_tarih`

It has a many-to-many relationship with `AlinanUrun` through `FaturaUrun`.

### `FaturaUrun`

- `id`
- `fatura`
- `urun`
- `miktar`

`FaturaUrun` connects an invoice to a purchased product and stores the purchased quantity.

### `CustomUser`

- Django `AbstractUser` fields
- `phone`
- `role`

The available role values are `admin` and `staff`.

## Testing

The repository contains Django `TestCase` placeholders and pytest HTTP integration tests.

Run Django tests from the backend directory:

```powershell
cd api
py -3 manage.py test
```

The HTTP integration tests use `requests` and require the Django server to be running:

```powershell
cd api
py -3 manage.py runserver
```

In another terminal from the project root:

```powershell
py -3 -m pytest tests
```

The integration tests may create or delete records and may depend on existing fixture IDs or local file paths. Several test files use fixed `127.0.0.1:8000` URLs and a data state that must be prepared before execution.

The test suites include:

- Menu product HTTP tests
- Category HTTP tests
- Purchased product HTTP tests
- Django test placeholders for the remaining applications

The live integration suite should be run against a disposable development database because some tests mutate and delete records.

## Screenshots

The following screenshots show the desktop application's existing screens and dialogs.

| Category Management | Stock Management |
|---|---|
| ![Category management](screenshots/01-category-management.png) | ![Stock management](screenshots/02-stock-management.png) |

| Stock List | Add Product |
|---|---|
| ![Stock list](screenshots/03-stock-list.png) | ![Add product dialog](screenshots/04-add-product.png) |

| Purchased Products | Purchased Products Detail |
|---|---|
| ![Purchased products](screenshots/05-purchased-products.png) | ![Purchased products view](screenshots/06-purchased-products.png) |

| Category Screen | Invoice Detail |
|---|---|
| ![Category screen](screenshots/07-category-management.png) | ![Invoice detail](screenshots/08-invoice-detail.png) |

| Previous Orders | Product Entry |
|---|---|
| ![Previous orders](screenshots/09-previous-orders.png) | ![Product entry dialog](screenshots/10-add-product.png) |

| Create User | Table Management |
|---|---|
| ![Create user](screenshots/11-create-user.png) | ![Table management](screenshots/12-table-management.png) |

| Add Purchased Product |
|---|
| ![Add purchased product](screenshots/13-add-purchased-product.png) |

