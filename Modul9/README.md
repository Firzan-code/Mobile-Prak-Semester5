# Modul IX Praktikum Pemrograman Mobile
**StatefulWidget dan Manajemen State Sederhana**

- **Nama**: Safri Firzan Sururi
- **NIM**: 240605110084
- **Kelas**: Praktikum Mobile A
- **Program Studi**: Teknik Informatika, UIN Maulana Malik Ibrahim Malang

---

## 📁 Struktur Direktori Modul 9

```text
Semester 5/Mobile Prak/Modul9/
├── tasbih_app/                                          # Proyek Flutter Lengkap
│   ├── lib/
│   │   ├── main.dart                                    # Program Tugas Utama (Tasbih Digital Circular Progress)
│   │   ├── percobaan1_counter.dart                      # Percobaan 1 (Counter App Increment/Decrement)
│   │   └── percobaan2_like_button.dart                  # Percobaan 2 (Like Button Toggle State)
│   ├── test/
│   │   └── widget_test.dart                             # Unit & Widget Testing State Interaktif
│   └── pubspec.yaml                                     # Dependensi simple_circular_progress_bar: ^1.0.2
├── 240605110084_Safri Firzan Sururi_Mobile Prak_Modul 9.docx  # Laporan Praktikum (.docx)
├── 240605110084_Safri Firzan Sururi_Mobile Prak_Modul 9.pdf   # Laporan Praktikum (.pdf)
├── Laporan_Modul_09.docx                                      # Salinan Laporan Word
├── Laporan_Modul_09.pdf                                       # Salinan Laporan PDF
├── screenshot_tugas_tasbih.png                                # Tangkapan Layar Tasbih Kondisi Awal (0)
└── screenshot_tugas_tasbih_hitung.png                         # Tangkapan Layar Tasbih Aktif (Progress Berjalan)
```

---

## 💡 Ringkasan Materi & Arsitektur

### 1. Perbedaan StatelessWidget vs StatefulWidget
* **StatelessWidget**: Tampilan antarmuka yang statis dan nilainya tidak berubah sepanjang siklus hidup widget (immutable).
* **StatefulWidget**: Widget dinamis yang dapat mempertahankan kondisi (*state*) internal dan merender ulang (*rebuild*) antarmuka secara konsisten saat terjadi interaksi pengguna dengan memanfaatkan fungsi `setState()`.

### 2. Penggunaan ValueNotifier pada Circular Progress Bar
Pada tugas aplikasi Tasbih Digital, pembaruan sudut busur lingkaran indikator progres (`SimpleCircularProgressBar`) dikontrol secara halus dan reaktif menggunakan objek `ValueNotifier<double>`:
```dart
void incrementCounter() {
  setState(() {
    if (counter < 33) {
      counter++;
      _valueNotifier.value = (counter / 33) * 100;
    }
  });
}
```
Ketika counter mencapai nilai maksimal 33, siklus dzikir terpenuhi. Tombol *FloatingActionButton* di bagian kanan bawah digunakan untuk mereset counter kembali ke 0.

---

## 🚀 Cara Menjalankan Aplikasi

1. Masuk ke direktori proyek:
   ```bash
   cd "C:\Users\Zann\OneDrive\Dokumen\Semester 5\Mobile Prak\Modul9\tasbih_app"
   ```
2. Jalankan aplikasi:
   * **Chrome (Web)**: `flutter run -d chrome`
   * **Windows (Desktop)**: `flutter run -d windows`
   * **Android**: `flutter run`
3. Menjalankan file percobaan khusus:
   * Percobaan 1: `flutter run -t lib/percobaan1_counter.dart`
   * Percobaan 2: `flutter run -t lib/percobaan2_like_button.dart`
