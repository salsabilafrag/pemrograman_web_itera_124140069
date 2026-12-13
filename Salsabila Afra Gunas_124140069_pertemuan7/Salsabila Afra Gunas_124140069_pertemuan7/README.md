# REST API Perpustakaan (Tugas Pertemuan 7)

| | |
|---|---|
| Nama | Salsabila Afra Gunas |
| NIM | 124140069 |
| Mata kuliah | Pemrograman Web ITERA |

Backend REST API dengan **Pyramid**, **SQLAlchemy**, **Marshmallow**, **Alembic**, **PostgreSQL**, dan **pytest**.

## Relasi Model

`Category` **1 — N** `Book`

| Tabel | Kolom |
|---|---|
| `categories` | `id` (PK), `name` (unik), `description`, `created_at` |
| `books` | `id` (PK), `title`, `author`, `isbn` (unik), `year`, `stock`, `category_id` (FK ke `categories.id`), `created_at` |

- `Category.books` dan `Book.category` dihubungkan dengan `relationship(..., back_populates=...)`.
- Foreign key memakai `ondelete="RESTRICT"`: kategori yang masih punya buku tidak bisa dihapus.

## Struktur Folder

```
app/
  models/     model SQLAlchemy
  schemas/    validasi input dan output (Marshmallow)
  services/   logika bisnis
  views/      menerima request, memanggil service, mengembalikan JSON
  routes.py   daftar URL
alembic/      migrasi database
tests/        unit test pytest
```

Alur request: `view → schema (validasi) → service → model → database`.

## Instalasi dan Konfigurasi

Prasyarat: Python 3.10+ dan PostgreSQL. Jalankan semua perintah dari folder proyek ini.

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -e ".[testing]"
```

Buat database:

```bash
createdb -U postgres perpustakaan      # atau lewat pgAdmin
```

Salin `.env.example` menjadi `.env` (`cp .env.example .env`, di Windows `copy .env.example .env`), lalu sesuaikan:

```
DATABASE_URL=postgresql+psycopg://postgres:password_kamu@localhost:5432/perpustakaan
```

## Migrasi Database (Alembic)

```bash
alembic upgrade head                              # membuat tabel
alembic revision --autogenerate -m "pesan"        # hanya jika model diubah
alembic downgrade -1                              # membatalkan migrasi terakhir
```

## Menjalankan Server

```bash
pserve development.ini --reload
```

Server berjalan di `http://localhost:6543`.

## Endpoint

| Method | URL | Fungsi |
|---|---|---|
| GET | `/api/categories` | Semua kategori |
| POST | `/api/categories` | Tambah kategori |
| GET | `/api/categories/{id}` | Detail kategori beserta bukunya |
| PUT | `/api/categories/{id}` | Ubah kategori |
| DELETE | `/api/categories/{id}` | Hapus kategori |
| GET | `/api/books` | Semua buku |
| POST | `/api/books` | Tambah buku |
| GET | `/api/books/{id}` | Detail buku |
| PUT | `/api/books/{id}` | Ubah buku |
| DELETE | `/api/books/{id}` | Hapus buku |

`PUT` mengganti seluruh data, jadi semua field wajib harus dikirim. Field opsional yang tidak dikirim kembali ke nilai awal (`description` kosong, `stock` 0).

### Contoh

```bash
curl -X POST http://localhost:6543/api/categories \
  -H "Content-Type: application/json" \
  -d '{"name": "Novel", "description": "Karya fiksi"}'

curl -X POST http://localhost:6543/api/books \
  -H "Content-Type: application/json" \
  -d '{"title": "Laskar Pelangi", "author": "Andrea Hirata", "isbn": "9789793062792", "year": 2005, "stock": 3, "category_id": 1}'
```

Contoh di atas untuk Bash. Di Windows, gunakan Postman atau Thunder Client.

## Aturan Validasi

| Field | Aturan |
|---|---|
| `name` | wajib, 3–100 karakter, unik (tanpa membedakan huruf besar/kecil) |
| `description` | opsional, maksimal 255 karakter |
| `title` | wajib, 1–200 karakter |
| `author` | wajib, 3–100 karakter |
| `isbn` | wajib, 13 digit angka, unik |
| `year` | wajib, bilangan bulat 1450 sampai tahun sekarang |
| `stock` | bilangan bulat, minimal 0 |
| `category_id` | wajib, harus merujuk kategori yang ada |

| Status | Arti |
|---|---|
| 200 / 201 / 204 | Berhasil / data dibuat / data dihapus |
| 400 | JSON rusak atau validasi gagal |
| 404 | Data atau endpoint tidak ditemukan |
| 409 | Data duplikat, atau kategori masih memiliki buku |

## Pengujian

```bash
pytest -v
```

Test memakai SQLite di memori, sehingga tidak perlu PostgreSQL dan tidak mengubah data asli.
