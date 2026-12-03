# Modul 13 – Operasi CRUD di Flutter dengan REST API

**Nama:** Safri Firzan Sururi · **NIM:** 240605110084 · **Kelas:** Praktikum Mobile A · **Mata Kuliah:** Praktikum Pemrograman Mobile

Aplikasi **Flutter CRUD API** (`flutter_crud_api`) yang mengimplementasikan operasi data dinamis **Create, Read, Update, Delete (CRUD)** menggunakan antarmuka REST API publik [JSONPlaceholder](https://jsonplaceholder.typicode.com/) via paket `http`.

---

## 1. Struktur Proyek

```text
flutter_crud_api/
├── lib/
│   └── main.dart                          # Model Post, MyApp, HomePage, operasi CRUD & Dialogs
├── test/
│   └── widget_test.dart                   # 5 skenario pengujian UI, validasi form, dan operasi HTTP Mock
└── pubspec.yaml                           # Dependensi http, intl, google_fonts
```

---

## 2. Konsep dan Implementasi Utama

| Konsep | Penjelasan & Implementasi |
|---|---|
| **Model Objek Dart** | Model `Post` dengan atribut `id`, `userId`, `title`, `body`, dan `createdAt`, dilengkapi factory constructor `Post.fromJson()` untuk mendeserialisasi payload JSON dari server. |
| **Operasi Create (POST)** | `createPost(title, body)` mengirimkan payload JSON ke `https://jsonplaceholder.typicode.com/posts` dengan header `application/json`. Respons status code `201` menandakan data berhasil dibuat. |
| **Operasi Update (PUT)** | `updatePost(id, title, body)` mengirimkan pembaruan data ke endpoint spesifik `/posts/1` (sesuai demo modul) dengan status code `200` dan mempertahankan waktu awal pembuatan (`createdAt`). |
| **Operasi Delete (DELETE)** | `deletePost(id)` mengirimkan request penghapusan ke `/posts/$id`. Status code `200` menandakan penghapusan berhasil, mereset `createdPost = null` agar antarmuka kembali ke tampilan awal. |
| **Dialog Interaktif** | Menggunakan `AlertDialog` untuk input form (`showAddPostDialog` dan `showUpdatePostDialog`) serta dialog konfirmasi aksi bahaya sebelum penghapusan (`showDeleteConfirmationDialog`). |
| **Manajemen State `setState()`** | Mengatur siklus hidup data lokal pada variabel `Post? createdPost`. Setiap operasi sukses secara otomatis memicu proses re-render tampilan. |
| **Karakteristik Mock API** | JSONPlaceholder merupakan REST API tiruan (mocking server). Seluruh operasi POST, PUT, dan DELETE disimulasikan berhasil (mengembalikan status HTTP 201/200) tanpa benar-benar mengubah basis data server secara permanen. |

---

## 3. Cara Menjalankan

Masuk ke direktori proyek:

```bash
cd flutter_crud_api
flutter pub get
flutter run
```

Untuk pengujian otomatis:

```bash
flutter test
flutter analyze
```

---

## 4. Hasil Pengujian

- `flutter analyze` → **No issues found!**
- `flutter test` → **All 5 tests passed!**
  1. Tampilan awal menampilkan teks instruksi dan tombol FAB tambah.
  2. Validasi input form: pesan peringatan muncul saat field Nama/Pekerjaan kosong.
  3. Alur Create: POST request berhasil mengembalikan ID 101 dan data terpasang pada Card.
  4. Alur Update: PUT request ke `/posts/1` berhasil memperbarui isi Card dan menampilkan SnackBar hijau.
  5. Alur Delete: DELETE request berhasil menghapus data, memicu SnackBar sukses, dan mereset antarmuka ke tampilan awal.
- **Pengujian Live Endpoint (JSONPlaceholder)**:
  - `POST /posts` → Status 201 Created (`id: 101`)
  - `PUT /posts/1` → Status 200 OK (`id: 1`)
  - `DELETE /posts/1` → Status 200 OK (`{}`)

---

## 5. Dokumentasi Screenshot

| 1. Tampilan Awal | 2. Dialog Tambah Post | 3. Card Post Baru | 4. Dialog Update |
|:---:|:---:|:---:|:---:|
| ![](screenshot_crud_awal.png) | ![](screenshot_crud_dialog_tambah.png) | ![](screenshot_crud_card_post.png) | ![](screenshot_crud_dialog_update.png) |
| Kondisi belum ada data post | Form input Nama & Pekerjaan | Hasil POST (Read Card + SnackBar) | Form edit terisi data aktif |

| 5. Post Terupdate | 6. Konfirmasi Hapus | 7. Post Terhapus | 8. Notifikasi Validasi/Error |
|:---:|:---:|:---:|:---:|
| ![](screenshot_crud_card_updated.png) | ![](screenshot_crud_dialog_konfirmasi_hapus.png) | ![](screenshot_crud_deleted.png) | ![](screenshot_crud_error.png) |
| Nilai baru di Card + SnackBar hijau | Dialog peringatan Hapus (merah) | Kembali kosong + SnackBar sukses | SnackBar merah input tidak boleh kosong |

---

## 6. Berkas Laporan

- Laporan Utama: `240605110084_Safri Firzan Sururi_Mobile Prak_Modul 13.docx` & `.pdf`
- Salinan Standar: `Laporan_Modul_13.docx` & `.pdf`
- Script Generator: `generate_report.py` (dieksekusi menggunakan `py -3.11 generate_report.py`)
