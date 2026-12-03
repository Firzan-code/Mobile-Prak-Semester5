# Modul 12 – Akses Lokasi dengan GPS di Flutter

**Nama:** Safri Firzan Sururi · **NIM:** 240605110084 · **Kelas:** Praktikum Mobile A · **Mata Kuliah:** Praktikum Pemrograman Mobile

Aplikasi **Lokasi Saya** (`lokasi_flutter`) yang mengimplementasikan pengambilan koordinat GPS perangkat secara real-time menggunakan paket `geolocator` dan konversi koordinat ke alamat terbaca (reverse geocoding) menggunakan paket `geocoding`.

---

## 1. Struktur Proyek

```text
lokasi_flutter/
├── android/
│   └── app/src/main/AndroidManifest.xml    # Izin ACCESS_FINE_LOCATION & ACCESS_COARSE_LOCATION
├── lib/
│   └── main.dart                          # MyApp, LocationScreen, _getLocation(), UI Card
├── test/
│   └── widget_test.dart                   # 4 skenario pengujian UI dan state
└── pubspec.yaml                           # Dependensi geolocator, geocoding, google_fonts
```

---

## 2. Konsep dan Implementasi Utama

| Konsep | Penjelasan & Implementasi |
|---|---|
| **Izin Android** | `<uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />` dan `ACCESS_COARSE_LOCATION` di `AndroidManifest.xml`. |
| **Pemeriksaan GPS** | `Geolocator.isLocationServiceEnabled()` memastikan layanan satelit/lokasi aktif sebelum meminta posisi. |
| **Permission Handling** | `Geolocator.checkPermission()` dan `Geolocator.requestPermission()` menangani status `denied` dan `deniedForever`. |
| **Akurasi Posisi** | `Geolocator.getCurrentPosition(desiredAccuracy: LocationAccuracy.high)` mengambil koordinat presisi tinggi. |
| **Reverse Geocoding** | `placemarkFromCoordinates(lat, lon)` mengubah koordinat menjadi objek `Placemark` untuk membaca `subLocality` (kecamatan) dan `subAdministrativeArea` (kota). |
| **State Management** | `StatefulWidget` dengan `setState()` mengelola 4 variabel: `_isLoading`, `_errorMessage`, `_kecamatan`, dan `_kota`. |
| **Proteksi Input** | Tombol `ElevatedButton` ("TAMPILKAN LOKASI SAAT INI") dinonaktifkan (`onPressed: _isLoading ? null : _getLocation`) untuk mencegah multiple request. |

---

## 3. Cara Menjalankan

Masuk ke folder proyek Flutter:

```bash
cd lokasi_flutter
flutter pub get
flutter run
```

Untuk menjalankan pengujian otomatis:

```bash
flutter test
flutter analyze
```

---

## 4. Hasil Pengujian

- `flutter analyze` → **No issues found!**
- `flutter test` → **All 4 tests passed!**
  1. Tampilan awal menampilkan teks instruksi dan tombol aktif.
  2. Tampilan loading menampilkan `CircularProgressIndicator` dan tombol dinonaktifkan.
  3. Tampilan sukses menampilkan data kelurahan/kecamatan dan kota.
  4. Tampilan error menampilkan pesan kesalahan berwarna merah saat GPS mati atau izin ditolak.
- `flutter build web --release` → Berhasil dikompilasi.

---

## 5. Dokumentasi Screenshot

| 1. Kondisi Awal | 2. Kondisi Loading | 3. Lokasi Sukses | 4. Kondisi Error |
|:---:|:---:|:---:|:---:|
| ![](screenshot_lokasi_awal.png) | ![](screenshot_lokasi_loading.png) | ![](screenshot_lokasi_sukses.png) | ![](screenshot_lokasi_error.png) |
| Tombol aktif, teks instruksi awal di dalam Card | Spinner berputar, tombol dinonaktifkan | Kelurahan/Kecamatan & Kota berhasil tampil | Pesan error GPS/izin ditolak berwarna merah |

---

## 6. Berkas Laporan

- Laporan Utama: `240605110084_Safri Firzan Sururi_Mobile Prak_Modul 12.docx` & `.pdf`
- Salinan Standar: `Laporan_Modul_12.docx` & `.pdf`
- Script Generator: `generate_report.py` (dieksekusi menggunakan `py -3.11 generate_report.py`)
