# Rencana Pelaksanaan Modul 4 — Widget Flexible dan Expanded
Praktikum Pemrograman Mobile A — Teknik Informatika UIN Maliki Malang
Mahasiswa: Safri Firzan Sururi (NIM: 240605110084)

## 1. Proyek dan Struktur Kode
- **Nama Proyek**: `demo_flexible` (`Modul4\demo_flexible`)
- **Berkas di `lib/`**:
  - `lib/main.dart`: Tugas utama — Aplikasi Pemutar Musik dengan **Control Bar** di `Scaffold.bottomNavigationBar`, `ThemeData.dark()`, `Container` (`Colors.black54`, `EdgeInsets.symmetric(horizontal: 8, vertical: 10)`), dan `Row` berisi 5 tombol ikon putih (`Shuffle`, `Previous`, `Play`, `Next`, `Repeat`), di mana 4 tombol memakai `Expanded` dan tombol `Play` memakai `Flexible(flex: 2, fit: FlexFit.tight)`.
  - `lib/percobaan1_flexible.dart`: Implementasi Percobaan 1 (`KotakBiruJempolKecil` dengan variasi `flex` dan `FlexFit.tight` / `FlexFit.loose`).
  - `lib/percobaan2_expanded.dart`: Implementasi Percobaan 2 (`_kotakUji` membandingkan widget Normal, `Flexible`, dan `Expanded` dalam `Column`).

## 2. Pengujian & Verifikasi
- `flutter analyze` → 0 issues.
- `flutter test` → Widget test memverifikasi `ThemeData.dark()`, keberadaan `bottomNavigationBar`, 5 tombol ikon putih, distribusi `Expanded` (4 tombol) & `Flexible(flex: 2, fit: FlexFit.tight)` (tombol Play), serta lebar tombol Play lebih besar dari tombol lain.
- `flutter build web --release` → Build sukses dan tangkapan layar aplikasi (840 × 1720 px) diambil via Chrome headless.

## 3. Dokumentasi & Laporan
- `README.md`, `generate_report.py`, `240605110084_Safri Firzan Sururi_Mobile Prak_Modul 4.docx/.pdf`, serta salinan `Laporan_Modul_04.docx/.pdf` dengan logo UIN Malang, format header/footer rapi, kode program lengkap, dan screenshot terverifikasi.
