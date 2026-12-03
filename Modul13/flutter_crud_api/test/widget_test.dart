import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:flutter_crud_api/main.dart';

void main() {
  testWidgets('1. Tampilan awal menampilkan teks petunjuk dan FAB',
      (WidgetTester tester) async {
    await tester.pumpWidget(const MyApp());

    expect(find.text('Demo CRUD client-server'), findsOneWidget);
    expect(find.text('Demo CRUD client-server di Flutter'), findsOneWidget);
    expect(find.byType(FloatingActionButton), findsOneWidget);
  });

  testWidgets('2. Validasi input kosong pada dialog tambah post',
      (WidgetTester tester) async {
    await tester.pumpWidget(const MyApp());

    // Tekan tombol FAB
    await tester.tap(find.byType(FloatingActionButton));
    await tester.pumpAndSettle();

    // Dialog muncul
    expect(find.text('Tambah Post'), findsOneWidget);

    // Tekan Simpan tanpa mengisi
    await tester.tap(find.text('Simpan'));
    await tester.pumpAndSettle();

    // SnackBar validasi muncul
    expect(find.text('Nama dan Pekerjaan harus diisi'), findsOneWidget);
  });

  testWidgets('3. Alur Create Post berhasil (POST 201) dan tampil di Card',
      (WidgetTester tester) async {
    final mockClient = MockClient((request) async {
      if (request.method == 'POST' &&
          request.url.toString() ==
              'https://jsonplaceholder.typicode.com/posts') {
        final body = jsonDecode(request.body);
        return http.Response(
          jsonEncode({
            'id': 101,
            'title': body['title'],
            'body': body['body'],
            'userId': 1,
          }),
          201,
          headers: {'content-type': 'application/json; charset=utf-8'},
        );
      }
      return http.Response('Not Found', 404);
    });

    await tester.pumpWidget(MaterialApp(
      home: HomePage(client: mockClient),
    ));

    // Buka dialog
    await tester.tap(find.byType(FloatingActionButton));
    await tester.pumpAndSettle();

    // Isi form
    await tester.enterText(
        find.widgetWithText(TextField, 'Nama'), 'Safri Firzan Sururi');
    await tester.enterText(
        find.widgetWithText(TextField, 'Pekerjaan'), 'Mobile Developer');

    // Simpan
    await tester.tap(find.text('Simpan'));
    await tester.pumpAndSettle();

    // Card muncul dengan data
    expect(find.text('Safri Firzan Sururi'), findsOneWidget);
    expect(find.text('Mobile Developer'), findsOneWidget);
    expect(find.text('id: 101'), findsOneWidget);
    expect(find.text('userID: 1'), findsOneWidget);
    expect(find.text('Post berhasil ditambahkan!'), findsOneWidget);
  });

  testWidgets('4. Alur Update Post berhasil (PUT 200) dan data Card terbarukan',
      (WidgetTester tester) async {
    final mockClient = MockClient((request) async {
      if (request.method == 'PUT' &&
          request.url.toString() ==
              'https://jsonplaceholder.typicode.com/posts/1') {
        final body = jsonDecode(request.body);
        return http.Response(
          jsonEncode({
            'id': 1,
            'title': body['title'],
            'body': body['body'],
            'userId': 1,
          }),
          200,
          headers: {'content-type': 'application/json; charset=utf-8'},
        );
      }
      return http.Response('Not Found', 404);
    });

    await tester.pumpWidget(MaterialApp(
      home: HomePage(
        client: mockClient,
        initialPost: Post(
          id: 101,
          userId: 1,
          title: 'Safri Firzan Sururi',
          body: 'Mobile Developer',
          createdAt: DateTime.now(),
        ),
      ),
    ));

    expect(find.text('Safri Firzan Sururi'), findsOneWidget);

    // Buka PopupMenuButton
    await tester.tap(find.byType(PopupMenuButton<String>));
    await tester.pumpAndSettle();

    // Pilih menu Update
    await tester.tap(find.text('Update'));
    await tester.pumpAndSettle();

    // Dialog Update terbuka
    expect(find.text('Update Post'), findsOneWidget);

    // Ganti isi text
    await tester.enterText(find.widgetWithText(TextField, 'Pekerjaan'),
        'Senior Flutter Engineer');

    // Klik tombol Update
    await tester.tap(find.widgetWithText(ElevatedButton, 'Update'));
    await tester.pumpAndSettle();

    // Data Card terupdate
    expect(find.text('Senior Flutter Engineer'), findsOneWidget);
    expect(find.text('Post berhasil diupdate!'), findsOneWidget);
  });

  testWidgets(
      '5. Alur Delete Post berhasil (DELETE 200) dan kembali ke tampilan awal',
      (WidgetTester tester) async {
    final mockClient = MockClient((request) async {
      if (request.method == 'DELETE' &&
          request.url.toString() ==
              'https://jsonplaceholder.typicode.com/posts/101') {
        return http.Response('{}', 200);
      }
      return http.Response('Not Found', 404);
    });

    await tester.pumpWidget(MaterialApp(
      home: HomePage(
        client: mockClient,
        initialPost: Post(
          id: 101,
          userId: 1,
          title: 'Safri Firzan Sururi',
          body: 'Mobile Developer',
          createdAt: DateTime.now(),
        ),
      ),
    ));

    expect(find.text('Safri Firzan Sururi'), findsOneWidget);

    // Buka menu dan klik Delete
    await tester.tap(find.byType(PopupMenuButton<String>));
    await tester.pumpAndSettle();
    await tester.tap(find.text('Delete'));
    await tester.pumpAndSettle();

    // Dialog konfirmasi hapus muncul
    expect(find.text('Konfirmasi Hapus'), findsOneWidget);

    // Klik Hapus
    await tester.tap(find.widgetWithText(ElevatedButton, 'Hapus'));
    await tester.pumpAndSettle();

    // Kembali ke tampilan kosong
    expect(find.text('Demo CRUD client-server di Flutter'), findsOneWidget);
    expect(find.text('Post berhasil dihapus!'), findsOneWidget);
  });
}
