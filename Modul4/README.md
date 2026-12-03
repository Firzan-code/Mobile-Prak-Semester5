# Modul 4 – Widget Flexible dan Expanded

**Nama:** Safri Firzan Sururi · **NIM:** 240605110084 · **Kelas:** Praktikum Mobile A · **Mata Kuliah:** Praktikum Pemrograman Mobile

Aplikasi **Control Bar Pemutar Musik** (`demo_flexible`) yang mengombinasikan widget `Row`, `Expanded`, dan `Flexible` (`flex: 2`, `fit: FlexFit.tight`) pada `Scaffold.bottomNavigationBar` dengan tema gelap (`ThemeData.dark()`).

---

## 1. Struktur Proyek

```text
demo_flexible/
├── lib/
│   ├── main.dart                     # Tugas: Control Bar Pemutar Musik (Row, Expanded, Flexible)
│   ├── percobaan1_flexible.dart      # Percobaan 1: KotakBiruJempolKecil (flex, tight vs loose)
│   └── percobaan2_expanded.dart      # Percobaan 2: _kotakUji (Normal vs Flexible vs Expanded)
├── test/
│   └── widget_test.dart              # Pengujian tema gelap, 5 ikon putih, proporsi Expanded & Flexible
└── pubspec.yaml
```

---

## 2. Konsep dan Spesifikasi Utama

| Komponen | Implementasi |
|---|---|
| Tema Aplikasi | `ThemeData.dark()` |
| Posisi Control Bar | `Scaffold.bottomNavigationBar` |
| Wadah Control Bar | `Container(padding: EdgeInsets.symmetric(horizontal: 8, vertical: 10), color: Colors.black54)` |
| 4 Tombol Samping | `Expanded` untuk `Icons.shuffle`, `Icons.skip_previous`, `Icons.skip_next`, dan `Icons.repeat` |
| Tombol Play | `Flexible(flex: 2, fit: FlexFit.tight)` dengan `Icons.play_circle_fill` (`size: 64`) |
| Warna Ikon | `Colors.white` |

---

## 3. Cara Menjalankan & Menguji

```bash
cd demo_flexible
flutter pub get
flutter run
```

Pengujian & analisis statis:

```bash
flutter analyze   # No issues found!
flutter test      # All 2 tests passed!
```

---

## 4. Screenshot

| Control Bar Pemutar Musik |
|:---:|
| ![](screenshot_tugas_pemutar_musik.png) |

---

## 5. Berkas Laporan

- Laporan Utama: `240605110084_Safri Firzan Sururi_Mobile Prak_Modul 4.docx` & `.pdf`
- Salinan Standar: `Laporan_Modul_04.docx` & `.pdf`
- Script Generator: `generate_report.py` (`py -3.11 generate_report.py`)
