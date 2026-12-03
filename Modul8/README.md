# Modul VIII Praktikum Pemrograman Mobile
**Navigasi Antar Halaman dengan Mengirimkan Argumen Menggunakan Named Route**

- **Nama**: Safri Firzan Sururi
- **NIM**: 240605110084
- **Kelas**: Praktikum Mobile A
- **Program Studi**: Teknik Informatika, UIN Maulana Malik Ibrahim Malang

---

## 📁 Struktur Direktori Modul 8

```text
Semester 5/Mobile Prak/Modul8/
├── navigasi_argumen/                                    # Proyek Flutter Lengkap
│   ├── lib/
│   │   ├── main.dart                                    # Entry Point Aplikasi & Named Route Registration
│   │   ├── home.dart                                    # Halaman Home (Fetch API & Kirim Argumen)
│   │   ├── tujuan.dart                                  # Halaman Tujuan (Extract ModalRoute & Tampil Detail)
│   │   ├── screen_arguments.dart                        # Model Data PODO (ScreenArguments)
│   │   └── percobaan1_screen_arguments.dart             # Percobaan Modul 8 Standar
│   ├── test/
│   │   └── widget_test.dart                             # Unit & Widget Testing Argumen Passing
│   └── pubspec.yaml                                     # Dependensi http: ^1.6.0
├── 240605110084_Safri Firzan Sururi_Mobile Prak_Modul 8.docx  # Laporan Praktikum (.docx)
├── 240605110084_Safri Firzan Sururi_Mobile Prak_Modul 8.pdf   # Laporan Praktikum (.pdf)
├── Laporan_Modul_08.docx                                      # Salinan Laporan Word
├── Laporan_Modul_08.pdf                                       # Salinan Laporan PDF
├── screenshot_tugas_home.png                                  # Tangkapan Layar Halaman Home (FreeToGame)
└── screenshot_tugas_detail.png                                # Tangkapan Layar Halaman Detail Game
```

---

## 💡 Ringkasan Materi & Arsitektur

### 1. Plain Old Dart Object (PODO)
Sebagai pembungkus data (*data carrier*), dibuat class `ScreenArguments`:
```dart
class ScreenArguments {
  final String cover;
  final String title;
  final String description;
  final String shortDesc;

  ScreenArguments(this.cover, this.title, this.description, this.shortDesc);
}
```

### 2. Pengiriman Argumen via Named Route
Pada saat kartu game ditekan (`GestureDetector` di `home.dart`):
```dart
Navigator.pushNamed(
  context,
  Tujuan.routeName,
  arguments: ScreenArguments(
    cover ?? '',
    title ?? '',
    description ?? '',
    shortDescription ?? '',
  ),
);
```

### 3. Ekstraksi Data di Halaman Tujuan
Pada `tujuan.dart`, data diambil dari rute aktif menggunakan `ModalRoute`:
```dart
final args = ModalRoute.of(context)!.settings.arguments as ScreenArguments;
```

### 4. Penanganan Kompatibilitas Lintas Platform & CORS
Agar gambar thumbnail dan screenshot game dari server FreeToGame dapat dimuat dengan sempurna di Flutter Web tanpa terhambat kebijakan pembatasan CORS kanvas (*tainted canvas security*), diterapkan URL transformer otomatis:
```dart
String _formatImageUrl(String url) {
  if (kIsWeb && url.isNotEmpty) {
    return 'https://wsrv.nl/?url=' + Uri.encodeComponent(url);
  }
  return url;
}
```

---

## 🚀 Cara Menjalankan Aplikasi

1. Masuk ke direktori proyek:
   ```bash
   cd "C:\Users\Zann\OneDrive\Dokumen\Semester 5\Mobile Prak\Modul8\navigasi_argumen"
   ```
2. Jalankan aplikasi:
   * **Chrome (Web)**: `flutter run -d chrome`
   * **Windows (Desktop)**: `flutter run -d windows`
   * **Android**: `flutter run`
