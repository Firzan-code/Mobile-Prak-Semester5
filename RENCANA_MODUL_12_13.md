# Rencana Pelaksanaan Modul 12 dan Modul 13
Praktikum Pemrograman Mobile A — Teknik Informatika UIN Maliki Malang
Mahasiswa: Safri Firzan Sururi (NIM: 240605110084)
Tanggal: 22 November 2026

Dokumen ini disusun sebagai panduan teknis dan acuan verifikasi sebelum mengeksekusi pembuatan proyek, penulisan kode, pengujian, serta penyusunan laporan untuk Modul 12 dan Modul 13.

---

## 1. Modul 12 — Akses Lokasi dengan GPS di Flutter

### 1.1. Profil dan Kebutuhan Proyek
* **Nama Proyek**: `lokasi_flutter`
* **Lokasi Folder**: `C:\Users\Zann\OneDrive\Dokumen\Semester 5\Mobile Prak\Modul12\lokasi_flutter`
* **Sumber Acuan**: `Modul 12.pdf`
* **Tujuan**:
  1. Mengambil lokasi perangkat menggunakan GPS di Flutter via paket `geolocator`.
  2. Mengonversi koordinat (latitude, longitude) menjadi alamat terbaca (reverse geocoding) via paket `geocoding`.
  3. Menangani izin lokasi (*permission handling*) Android (`ACCESS_FINE_LOCATION`, `ACCESS_COARSE_LOCATION`).
  4. Menangani status loading, error (GPS mati / izin ditolak), dan data sukses secara responsif menggunakan `setState()`.

### 1.2. Arsitektur dan Komponen Kode
* **`pubspec.yaml`**:
  - `geolocator`: versi stabil yang kompatibel.
  - `geocoding`: versi stabil yang kompatibel.
  - `google_fonts`: font Poppins.
* **`android/app/src/main/AndroidManifest.xml`**:
  - Penambahan tag `<uses-permission>` untuk `ACCESS_FINE_LOCATION` dan `ACCESS_COARSE_LOCATION`.
* **`lib/main.dart`**:
  - `MyApp`: Root widget `MaterialApp`, judul "Lokasi Saya", tema indigo (`primaryColor: Color(0xFF1A237E)`), `google_fonts` Poppins.
  - `LocationScreen` / `GeolocationScreen` (`StatefulWidget`):
    - Variabel State: `_kecamatan` (String?), `_kota` (String?), `_isLoading` (bool), `_errorMessage` (String?).
    - Method `_getLocation()`:
      - Validasi layanan GPS aktif (`isLocationServiceEnabled`).
      - Validasi dan permintaan izin (`checkPermission`, `requestPermission`).
      - Pengambilan posisi (`getCurrentPosition`).
      - Reverse geocoding (`placemarkFromCoordinates`).
      - Error handling via `try-catch` dan penonaktifan loading di `finally`.
    - UI: `Scaffold`, `AppBar`, `Card` dengan konten adaptif sesuai state, dan `ElevatedButton` ("TAMPILKAN LOKASI SAAT INI") yang dinonaktifkan saat `_isLoading == true`.

### 1.3. Batasan Lingkungan & Rencana Pengujian
* Karena perangkat fisik Android dan emulator AVD tidak terpasang di host, eksekusi pengujian aplikasi dilakukan menggunakan:
  1. Unit & Widget Test Flutter (`flutter test`) untuk memverifikasi logika state, navigasi, dan handling kondisi (awal, loading, sukses, error) secara deterministik.
  2. Flutter Web (`kIsWeb`) / browser testing untuk visualisasi antarmuka dan penangkapan screenshot.
* Semua kondisi pengujian dan asal data dilaporkan secara transparan (data simulasi terkontrol/pengujian vs live device).
* 4 Kondisi Screenshot yang wajib diambil:
  1. Tampilan Awal: Tombol aktif, teks instruksi di dalam Card.
  2. Tampilan Loading: Tombol dinonaktifkan, spinner indikator progress aktif.
  3. Tampilan Sukses: Informasi kelurahan/kecamatan dan kota berhasil ditampilkan.
  4. Tampilan Error: Menampilkan pesan kesalahan (misal: "Layanan lokasi tidak aktif" atau izin ditolak) berwarna merah.

---

## 2. Modul 13 — Operasi CRUD dengan REST API

### 2.1. Profil dan Kebutuhan Proyek
* **Nama Proyek**: `flutter_crud_api`
* **Lokasi Folder**: `C:\Users\Zann\OneDrive\Dokumen\Semester 5\Mobile Prak\Modul13\flutter_crud_api`
* **Sumber Acuan**: `Modul 13.pdf`
* **Tujuan**:
  1. Mengimplementasikan operasi CRUD (Create, Read, Update, Delete) menggunakan REST API publik JSONPlaceholder (`https://jsonplaceholder.typicode.com`).
  2. Menggunakan paket `http` untuk mengirim request HTTP (POST, PUT, DELETE).
  3. Mengelola operasi asinkron (`async`/`await`) dan parsing JSON ke model objek Dart (`Post.fromJson`).
  4. Mengelola state lokal (`createdPost`) dengan `setState()` dan menyajikan UI interaktif (Card, AlertDialog, SnackBar, PopupMenuButton).

### 2.2. Arsitektur dan Komponen Kode
* **`pubspec.yaml`**: `http`, `intl`, `google_fonts`.
* **`lib/main.dart`**:
  - Model `Post`: `id`, `userId`, `title`, `body`, `createdAt`, `Post.fromJson`.
  - `MyApp`: Root widget `MaterialApp`, tema indigo dengan styling `Montserrat`.
  - `HomePage` (`StatefulWidget`):
    - State: `Post? createdPost`.
    - Method `createPost(title, body)`: POST ke `/posts`, response code 201 -> parse JSON -> `setState()`.
    - Method `updatePost(id, title, body)`: PUT ke `/posts/1` (sesuai spesifikasi modul demo), response code 200 -> parse JSON -> `setState()` mempertahankan `createdAt` asli.
    - Method `deletePost(id)`: DELETE ke `/posts/$id`, response code 200 -> `createdPost = null` -> `setState()`.
    - Dialog Helper: `showAddPostDialog()`, `showUpdatePostDialog()`, `showDeleteConfirmationDialog()`.
    - UI: `Scaffold`, `AppBar`, `FloatingActionButton`, `Card` dengan `PopupMenuButton` ('update' dan 'delete'), format waktu `intl` WIB.

### 2.3. Rencana Pengujian Modul 13
* Pengujian langsung (live request) ke REST API JSONPlaceholder.
* Penjelasan eksplisit mengenai karakteristik simulasi JSONPlaceholder (tidak persisten di server publik).
* Pengambilan screenshot untuk seluruh alur:
  1. Tampilan Awal (kosong)
  2. Dialog Tambah Post
  3. Data Berhasil Dibuat (Card Post muncul)
  4. Dialog Update Post (prefilled)
  5. Data Berhasil Diupdate & SnackBar Hijau
  6. Dialog Konfirmasi Hapus Post
  7. Data Berhasil Dihapus & SnackBar Sukses (kembali ke tampilan awal)
  8. Notifikasi Error / Validasi Form Kosong

---

## 3. Rencana Pembuatan Laporan & Generator Python

* Setiap modul akan dilengkapi dengan:
  1. `README.md` (arsitektur, dokumentasi kode, cara menjalankan, dan hasil pengujian).
  2. `generate_report.py` (pembuat dokumen DOCX berstandar format UIN Malang: margin 4-3-3-3 cm, font Times New Roman 12 pt, cover resmi).
  3. Laporan `.docx` dan `.pdf` ganda:
     - `240605110084_Safri Firzan Sururi_Mobile Prak_Modul N.docx` & `.pdf`
     - `Laporan_Modul_NN.docx` & `.pdf`
  4. Konversi otomatis dari DOCX ke PDF via Word COM (`win32com.client`) agar layout halaman dan gambar tetap presisi.
  5. Verifikasi visual dan integritas PDF menggunakan PyMuPDF.

---

## 4. Pembaruan Status & Catatan Obsidian
* Setelah seluruh implementasi, pengujian, dan berkas laporan selesai dihasilkan dan diverifikasi, status pada catatan Obsidian `C:\Users\Zann\OneDrive\Dokumen\Obsidian Vault\Tugas\Mobile Prak.md` akan diperbarui secara lengkap.
