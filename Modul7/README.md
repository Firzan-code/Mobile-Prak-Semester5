# Modul VII Praktikum Pemrograman Mobile
**Navigasi Antar Halaman Menggunakan MaterialPageRoute dan Named Route**

- **Nama**: Safri Firzan Sururi
- **NIM**: 240605110084
- **Kelas**: Praktikum Mobile A
- **Program Studi**: Teknik Informatika, UIN Maulana Malik Ibrahim Malang

---

## 📁 Struktur Direktori Modul 7

```text
Semester 5/Mobile Prak/Modul7/
├── demo_navigasi/                                       # Proyek Flutter Lengkap
│   ├── lib/
│   │   ├── main.dart                                    # Program Tugas Utama (Named Route Navigation)
│   │   ├── home.dart                                    # Halaman Utama (HomePage)
│   │   ├── tujuan.dart                                  # Halaman Tujuan (TujuanPage)
│   │   ├── percobaan1_material_page_route.dart          # Percobaan 1 (MaterialPageRoute)
│   │   └── percobaan2_named_route.dart                  # Percobaan 2 (Named Route Standar)
│   ├── test/
│   │   └── widget_test.dart                             # Unit & Widget Testing Navigasi
│   └── pubspec.yaml
├── 240605110084_Safri Firzan Sururi_Mobile Prak_Modul 7.docx  # Laporan Praktikum (.docx)
├── 240605110084_Safri Firzan Sururi_Mobile Prak_Modul 7.pdf   # Laporan Praktikum (.pdf)
├── Laporan_Modul_07.docx                                      # Salinan Laporan Word
├── Laporan_Modul_07.pdf                                       # Salinan Laporan PDF
├── screenshot_tugas_home.png                                  # Tangkapan Layar Halaman Utama
└── screenshot_tugas_tujuan.png                                # Tangkapan Layar Halaman Tujuan
```

---

## 💡 Ringkasan Materi & Implementasi

### 1. MaterialPageRoute (Percobaan 1)
Pada metode navigasi langsung (`MaterialPageRoute`), halaman tujuan dipanggil secara langsung menggunakan:
```dart
Navigator.push(
  context,
  MaterialPageRoute(builder: (context) => const Tujuan()),
);
```
Dan kembali ke halaman sebelumnya menggunakan `Navigator.pop(context);`. Metode ini cocok untuk navigasi sederhana tanpa memerlukan registrasi rute terpusat.

### 2. Named Route (Percobaan 2 & Tugas)
Pada pendekatan `Named Route`, seluruh halaman didaftarkan pada tabel rute (`routes:`) di `MaterialApp`:
```dart
MaterialApp(
  initialRoute: '/',
  routes: {
    '/': (context) => const HomePage(),
    '/tujuan': (context) => const TujuanPage(),
  },
)
```
Perpindahan halaman dilakukan dengan memanggil rute bernama:
```dart
Navigator.pushNamed(context, '/tujuan');
```
Serta ditutup kembali menggunakan:
```dart
Navigator.pop(context);
```

---

## 🚀 Cara Menjalankan Aplikasi

1. Masuk ke direktori proyek:
   ```bash
   cd "C:\Users\Zann\OneDrive\Dokumen\Semester 5\Mobile Prak\Modul7\demo_navigasi"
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
   * **Android / Emulator**:
     ```bash
     flutter run
     ```
3. Menjalankan file percobaan khusus:
   * Percobaan 1: `flutter run -t lib/percobaan1_material_page_route.dart`
   * Percobaan 2: `flutter run -t lib/percobaan2_named_route.dart`
