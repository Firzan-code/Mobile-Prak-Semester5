# Modul VI Praktikum Pemrograman Mobile
**Widget GridView, ListView, GridView.builder, dan ListView.builder**

- **Nama**: Safri Firzan Sururi
- **NIM**: 240605110084
- **Kelas**: Praktikum Mobile A
- **Program Studi**: Teknik Informatika, UIN Maulana Malik Ibrahim Malang

---

## 📁 Struktur Direktori Modul 6

```text
Semester 5/Mobile Prak/Modul6/
├── demo_listview_builder/                      # Proyek Flutter Lengkap
│   ├── assets/
│   │   └── icon/                               # Aset Icon Percobaan 1 & 2
│   │       ├── boy.png
│   │       ├── timetable.png
│   │       ├── homeschooling.png
│   │       ├── clipboard.png
│   │       ├── marks.png
│   │       └── pencil.png
│   ├── lib/
│   │   ├── main.dart                           # Program Tugas Utama (ListView.builder Game API)
│   │   ├── percobaan1_gridview.dart            # Percobaan 1 (GridView)
│   │   ├── percobaan2_listview.dart            # Percobaan 2 (ListView)
│   │   ├── percobaan3_gridview_builder.dart    # Percobaan 3 (GridView.builder API Berita)
│   │   └── percobaan4_listview_builder.dart    # Percobaan 4 (ListView.builder API Berita)
│   ├── pubspec.yaml                            # Konfigurasi dependensi http: ^1.6.0 & assets
│   └── test/
│       └── widget_test.dart
├── 240605110084_Safri Firzan Sururi_Mobile Prak_Modul 6.docx  # Laporan Praktikum (.docx)
├── 240605110084_Safri Firzan Sururi_Mobile Prak_Modul 6.pdf   # Laporan Praktikum (.pdf)
├── Laporan_Modul_06.docx                                      # Salinan Laporan Word
├── Laporan_Modul_06.pdf                                       # Salinan Laporan PDF
├── screenshot_mobile.png                                      # Bukti Screenshot Tampilan Mobile
└── screenshot_tugas.png                                       # Bukti Screenshot Tampilan Desktop/Web
```

---

## 🔍 Penjelasan Masalah "Kenapa Gambar Tidak Muncul" (CORS Issue)

Saat menjalankan proyek di **Google Chrome / Flutter Web (`flutter run -d chrome`)**, gambar thumbnail dari server FreeToGame API awalnya muncul sebagai ikon gambar rusak (*broken image*).

### 1. Penyebab Utama
* **CORS (Cross-Origin Resource Sharing) Policy**: Server FreeToGame (`https://www.freetogame.com`) tidak menyertakan header `Access-Control-Allow-Origin: *` pada file gambar thumbnail statisnya.
* **Canvas Security pada Browser**: Flutter Web (menggunakan engine CanvasKit atau HTML canvas) memblokir rendering gambar dari domain pihak ketiga yang tidak memiliki izin CORS ke dalam `<canvas>` (*tainted canvas security restriction*).
* **Di Platform Native (Android / Windows Desktop)**: Masalah ini **TIDAK terjadi**, karena di Android dan Windows desktop Flutter menggunakan native socket HTTP client (`dart:io` `HttpClient`) yang bebas dari batasan CORS browser.

### 2. Solusi yang Diterapkan di `lib/main.dart`
Agar aplikasi dapat berjalan lancar di **semua platform** (termasuk Chrome Web tanpa perlu konfigurasi khusus flag browser):
```dart
import 'package:flutter/foundation.dart';

// Di dalam fungsi _listItem:
final finalUrl = kIsWeb ? 'https://wsrv.nl/?url=${Uri.encodeComponent(url)}' : url;

ClipRRect(
  borderRadius: BorderRadius.circular(5),
  child: Image.network(
    finalUrl,
    width: 70,
    height: 70,
    fit: BoxFit.cover,
    ...
  ),
)
```
* Saat dijalankan di **Web (`kIsWeb == true`)**: URL gambar otomatis dialirkan melalui proxy cache aman ber-CORS (`wsrv.nl`), sehingga Chrome langsung menampilkan gambar dengan jernih.
* Saat dijalankan di **Android / Windows**: Aplikasi langsung mengunduh dari URL asli tanpa perantara.

---

## 🚀 Cara Menjalankan Aplikasi

1. Buka folder proyek di terminal:
   ```bash
   cd "C:\Users\Zann\OneDrive\Dokumen\Semester 5\Mobile Prak\Modul6\demo_listview_builder"
   ```
2. Jalankan aplikasi pada platform yang diinginkan:
   * **Chrome (Web)**:
     ```bash
     flutter run -d chrome
     ```
   * **Windows (Desktop)**:
     ```bash
     flutter run -d windows
     ```
   * **Android (Emulator / HP)**:
     ```bash
     flutter run
     ```
