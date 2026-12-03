import 'dart:async';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:lokasi_flutter/main.dart';

void main() {
  testWidgets('1. Tampilan awal menampilkan teks instruksi dan tombol aktif',
      (WidgetTester tester) async {
    await tester.pumpWidget(const MyApp());

    expect(find.text('Lokasi Saya'), findsOneWidget);
    expect(find.text('Tekan tombol untuk menampilkan lokasi.'), findsOneWidget);
    expect(find.text('TAMPILKAN LOKASI SAAT INI'), findsOneWidget);

    final button = tester.widget<ElevatedButton>(find.byType(ElevatedButton));
    expect(button.onPressed, isNotNull);
  });

  testWidgets(
      '2. Tampilan loading menampilkan CircularProgressIndicator dan menonaktifkan tombol',
      (WidgetTester tester) async {
    final completer = Completer<Map<String, String>>();

    await tester.pumpWidget(MaterialApp(
      home: LocationScreen(
        mockLocationProvider: () => completer.future,
      ),
    ));

    // Tekan tombol
    await tester.tap(find.text('TAMPILKAN LOKASI SAAT INI'));
    await tester.pump(); // memicu setState isLoading = true

    // Indikator loading muncul
    expect(find.byType(CircularProgressIndicator), findsOneWidget);

    // Tombol dinonaktifkan
    final button = tester.widget<ElevatedButton>(find.byType(ElevatedButton));
    expect(button.onPressed, isNull);

    // Selesaikan proses
    completer.complete({'kecamatan': 'Lowokwaru', 'kota': 'Kota Malang'});
    await tester.pumpAndSettle();
  });

  testWidgets('3. Tampilan sukses menampilkan nama kecamatan dan kota',
      (WidgetTester tester) async {
    await tester.pumpWidget(MaterialApp(
      home: LocationScreen(
        mockLocationProvider: () async => {
          'kecamatan': 'Lowokwaru',
          'kota': 'Kota Malang',
        },
      ),
    ));

    await tester.tap(find.text('TAMPILKAN LOKASI SAAT INI'));
    await tester.pumpAndSettle();

    expect(find.text('Kelurahan/Kecamatan: Lowokwaru'), findsOneWidget);
    expect(find.text('Kota: Kota Malang'), findsOneWidget);
    expect(find.byType(CircularProgressIndicator), findsNothing);

    final button = tester.widget<ElevatedButton>(find.byType(ElevatedButton));
    expect(button.onPressed, isNotNull);
  });

  testWidgets('4. Tampilan error menampilkan pesan kesalahan saat GPS mati / gagal',
      (WidgetTester tester) async {
    await tester.pumpWidget(MaterialApp(
      home: LocationScreen(
        mockLocationProvider: () async {
          throw Exception('Layanan lokasi tidak aktif. Mohon aktifkan GPS.');
        },
      ),
    ));

    await tester.tap(find.text('TAMPILKAN LOKASI SAAT INI'));
    await tester.pumpAndSettle();

    expect(
        find.text('Layanan lokasi tidak aktif. Mohon aktifkan GPS.'), findsOneWidget);
    expect(find.byType(CircularProgressIndicator), findsNothing);

    final button = tester.widget<ElevatedButton>(find.byType(ElevatedButton));
    expect(button.onPressed, isNotNull);
  });
}
