# Modul 11 – Manajemen State dengan GetX

**Nama:** Safri Firzan Sururi · **NIM:** 240605110084 · **Kelas:** Praktikum Mobile A

Aplikasi **Tasbih Digital** (`tasbih_getx`), versi ulang tasbih Modul 9 yang memakai **GetX** sebagai pengganti `setState()`.

## Struktur Proyek

```
tasbih_getx/lib/
├── main.dart                         # GetMaterialApp, tema seed hijau
├── model/                            # (disiapkan sesuai struktur modul)
├── viewmodel/
│   └── tasbih_controller.dart        # TasbihController extends GetxController
└── view/
    └── home.dart                     # StatelessWidget + Get.put + Obx
```

## Konsep Utama

| Konsep | Implementasi |
|---|---|
| Controller | `TasbihController extends GetxController` |
| Variabel reaktif | `counter = 0.0.obs`, `progress = 0.0.obs`, `maxCount = 33` |
| Dependency injection | `Get.put(TasbihController())` |
| UI reaktif | `Obx(() => Text(...))`, `Obx(() => LinearProgressIndicator(...))` |
| Aksi | Fingerprint → `incrementCounter`, FAB → `resetCounter` |

## setState() (Modul 9) vs GetX (Modul 11)

| Aspek | setState() | GetX |
|---|---|---|
| Widget | StatefulWidget | StatelessWidget |
| Letak logika | Di kelas State (campur UI) | Di controller terpisah |
| Update UI | Panggil `setState()` manual | Otomatis saat `.obs` berubah |
| Rebuild | Seluruh `build()` | Hanya isi `Obx` |
| Progress | `ValueNotifier` + `dispose()` | `progress.obs` |

## Cara Menjalankan

```bash
cd tasbih_getx
flutter pub get
flutter run
```

## Pengujian

- `flutter analyze` → **No issues found**
- `flutter test` → lolos:
  - unit test controller: batas 33, progress 100%, reset ke 0
  - widget test: 11 ketukan → angka 11 & progress 11/33, reset → 0

## Screenshot

| Awal | Setelah 11 ketukan | Setelah reset |
|---|---|---|
| ![](screenshot_tasbih_awal.png) | ![](screenshot_tasbih_hitung.png) | ![](screenshot_tasbih_reset.png) |

## Laporan

- `240605110084_Safri Firzan Sururi_Mobile Prak_Modul 11.docx` / `.pdf`
- Salinan: `Laporan_Modul_11.docx` / `.pdf`
- Dibuat dengan `py -3.11 generate_report.py`
