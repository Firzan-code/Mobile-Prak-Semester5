import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:google_fonts/google_fonts.dart';
import 'package:geolocator/geolocator.dart';
import 'package:geocoding/geocoding.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'Lokasi Saya',
      theme: ThemeData(
        primarySwatch: Colors.indigo,
        textTheme: GoogleFonts.poppinsTextTheme(
          Theme.of(context).textTheme,
        ),
      ),
      home: const LocationScreen(),
    );
  }
}

class LocationScreen extends StatefulWidget {
  final Future<Map<String, String>> Function()? mockLocationProvider;

  const LocationScreen({super.key, this.mockLocationProvider});

  @override
  State<LocationScreen> createState() => _LocationScreenState();
}

class _LocationScreenState extends State<LocationScreen> {
  String? _kecamatan;
  String? _kota;
  bool _isLoading = false;
  String? _errorMessage;

  @override
  void initState() {
    super.initState();
    // Pada web/pengujian terkontrol, membaca parameter url untuk demo visual
    if (kIsWeb) {
      final stateParam = Uri.base.queryParameters['state'];
      if (stateParam == 'loading') {
        _isLoading = true;
      } else if (stateParam == 'success') {
        _kecamatan = 'Lowokwaru';
        _kota = 'Kota Malang';
      } else if (stateParam == 'error') {
        _errorMessage = 'Layanan lokasi tidak aktif. Mohon aktifkan GPS.';
      }
    }
  }

  Future<void> _getLocation() async {
    // 1. Set status loading dan reset data
    setState(() {
      _isLoading = true; // Menandai aplikasi sedang memproses lokasi
      _errorMessage = null; // Menghapus pesan error sebelumnya
      _kecamatan = null; // Menghapus data kecamatan sebelumnya
      _kota = null; // Menghapus data kota sebelumnya
    });

    try {
      if (widget.mockLocationProvider != null) {
        // Mode pengujian/simulasi terkontrol
        final result = await widget.mockLocationProvider!();
        if (!mounted) return;
        setState(() {
          _kecamatan = result['kecamatan'];
          _kota = result['kota'];
        });
        return;
      }

      // 2. Cek apakah layanan lokasi (GPS) aktif
      bool serviceEnabled = await Geolocator.isLocationServiceEnabled();
      if (!serviceEnabled) {
        // Jika GPS tidak aktif, tampilkan pesan error
        throw Exception('Layanan lokasi tidak aktif. Mohon aktifkan GPS.');
      }

      // 3. Periksa izin akses lokasi
      LocationPermission permission = await Geolocator.checkPermission();
      if (permission == LocationPermission.denied) {
        // Jika izin belum diberikan, minta izin kepada pengguna
        permission = await Geolocator.requestPermission();
        if (permission == LocationPermission.denied) {
          throw Exception('Izin lokasi ditolak oleh pengguna.');
        }
      }
      if (permission == LocationPermission.deniedForever) {
        // Jika izin ditolak permanen, beri instruksi untuk mengubah pengaturan
        throw Exception(
            'Izin lokasi ditolak permanen. Anda harus mengubahnya di pengaturan aplikasi.');
      }

      // 4. Ambil posisi perangkat saat ini
      Position position = await Geolocator.getCurrentPosition(
          desiredAccuracy: LocationAccuracy.high); // Presisi tinggi

      // 5. Lakukan reverse geocoding untuk mengubah koordinat menjadi alamat
      List<Placemark> placemarks =
          await placemarkFromCoordinates(position.latitude, position.longitude);

      if (placemarks.isNotEmpty) {
        // Ambil data lokasi pertama dari hasil reverse geocoding
        Placemark place = placemarks[0];
        if (!mounted) return;
        setState(() {
          _kecamatan = place.subLocality ?? place.locality ?? '-';
          _kota = place.subAdministrativeArea ?? place.administrativeArea ?? '-';
        });
      } else {
        // Jika tidak ada data alamat yang ditemukan
        throw Exception('Tidak dapat menemukan informasi alamat.');
      }
    } catch (e) {
      // 6. Tangani error dan tampilkan pesan
      if (!mounted) return;
      setState(() {
        _errorMessage = e.toString().replaceAll("Exception: ", "");
      });
    } finally {
      // 7. Hentikan status loading
      if (mounted) {
        setState(() {
          _isLoading = false;
        });
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text(
          'Lokasi Saya',
          style: TextStyle(
            color: Colors.white,
          ),
        ),
        backgroundColor: const Color(0xFF1A237E),
      ),
      body: Padding(
        padding: const EdgeInsets.all(10.0),
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Card(
              elevation: 4.0,
              shape: RoundedRectangleBorder(
                  borderRadius: BorderRadius.circular(12.0)),
              child: Container(
                padding: const EdgeInsets.symmetric(
                    vertical: 32.0, horizontal: 10.0),
                child: _isLoading
                    ? const Center(child: CircularProgressIndicator())
                    : (_errorMessage != null)
                        ? Text(
                            _errorMessage!,
                            textAlign: TextAlign.center,
                            style: const TextStyle(color: Colors.red),
                          )
                        : (_kecamatan == null && _kota == null)
                            ? const Text(
                                'Tekan tombol untuk menampilkan lokasi.',
                                textAlign: TextAlign.center,
                              )
                            : Column(
                                crossAxisAlignment: CrossAxisAlignment.start,
                                children: [
                                  Text(
                                    'Kelurahan/Kecamatan: $_kecamatan',
                                    style: const TextStyle(
                                      fontSize: 16,
                                      fontWeight: FontWeight.bold,
                                    ),
                                  ),
                                  const SizedBox(height: 10),
                                  Text(
                                    'Kota: $_kota',
                                    style: const TextStyle(
                                      fontSize: 16,
                                      fontWeight: FontWeight.bold,
                                    ),
                                  ),
                                ],
                              ),
              ),
            ),
            const SizedBox(height: 40),
            ElevatedButton(
              onPressed: _isLoading ? null : _getLocation,
              style: ElevatedButton.styleFrom(
                backgroundColor: const Color(0xFF1A237E),
                padding: const EdgeInsets.symmetric(vertical: 16.0),
                shape: RoundedRectangleBorder(
                  borderRadius: BorderRadius.circular(12.0),
                ),
                elevation: 5.0,
              ),
              child: const Text(
                'TAMPILKAN LOKASI SAAT INI',
                style: TextStyle(
                  fontSize: 16,
                  color: Colors.white,
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}
