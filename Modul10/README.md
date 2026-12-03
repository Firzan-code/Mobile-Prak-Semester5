# Modul 10 – Desain GUI, Navigasi, dan Integrasi API dengan JSON Serialization

**Nama:** Safri Firzan Sururi · **NIM:** 240605110084 · **Kelas:** Praktikum Mobile A

Aplikasi **Game Store** (`game_app`) yang mengambil data dari API [FreeToGame](https://www.freetogame.com/api-doc), disusun dengan pola **MVVM**.

## Struktur Proyek

```
game_app/lib/
├── main.dart                 # MaterialApp + named routes ('/', '/detail')
├── model/
│   ├── game.dart             # Model Game, fromJson manual
│   ├── detailgame.dart       # @JsonSerializable: DetailGame, MinimumSystemRequirements, Screenshot
│   └── detailgame.g.dart     # hasil build_runner
├── viewmodel/
│   └── fetchgame.dart        # fetchGames(), fetchDataFromAPI(id), imageUrl() (proxy khusus web)
└── view/
    ├── home.dart             # Search bar + FutureBuilder + ListView (maks. 25 game)
    └── detail.dart           # Header + back, requirements, 3 screenshot horizontal, ReadMoreText
```

## Dependensi

| Paket | Fungsi |
|---|---|
| `http` | Request REST API |
| `json_annotation` | Anotasi `@JsonSerializable` |
| `readmore` | Deskripsi panjang dengan tombol more/less |
| `build_runner`, `json_serializable` (dev) | Membuat `detailgame.g.dart` |

## Cara Menjalankan

```bash
cd game_app
flutter pub get
dart run build_runner build --delete-conflicting-outputs
flutter run            # atau: flutter run -d chrome / -d windows
```

## Alur Navigasi

1. `Home` menampilkan daftar game dari `GET /api/games`.
2. Saat item di-tap: `Navigator.pushNamed(context, '/detail', arguments: game.id)`.
3. Route `/detail` di `main.dart` membaca `ModalRoute.of(context)!.settings.arguments as int`.
4. `Detail` memanggil `GET /api/game?id=<id>` dan mengubah JSON dengan `DetailGame.fromJson()`.
5. Tombol back memanggil `Navigator.pop(context)`.

## Catatan Teknis

- Game berbasis browser tidak punya `minimum_system_requirements`. Field itu dibuat nullable dan diberi `@JsonKey(defaultValue: '-')`, jadi tidak crash dan tampil `-`.
- Future daftar game disimpan di `initState`, jadi mengetik di search bar tidak memanggil API ulang.
- Di **Flutter Web**, gambar freetogame.com terblokir CORS dan dialirkan lewat proxy `wsrv.nl`. Di Android/Windows dipakai URL asli.

## Pengujian

- `flutter analyze` → **No issues found**
- `flutter test` → lolos (unit test `Game.fromJson` & `DetailGame.fromJson`, termasuk kasus requirement null)

## Screenshot

| Home | Pencarian "war" | Detail | ReadMore dibuka | Detail (game browser) |
|---|---|---|---|---|
| ![](screenshot_home.png) | ![](screenshot_search.png) | ![](screenshot_detail.png) | ![](screenshot_detail_more.png) | ![](screenshot_detail_browser_game.png) |

## Laporan

- `240605110084_Safri Firzan Sururi_Mobile Prak_Modul 10.docx` / `.pdf`
- Salinan: `Laporan_Modul_10.docx` / `.pdf`
- Dibuat dengan `py -3.11 generate_report.py`
