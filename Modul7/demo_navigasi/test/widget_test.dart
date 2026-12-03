import 'package:flutter_test/flutter_test.dart';
import 'package:demo_navigasi/main.dart';

void main() {
  testWidgets('Navigasi Named Route Test', (WidgetTester tester) async {
    await tester.pumpWidget(const MyApp());
    expect(find.text('Aplikasi Navigasi Flutter'), findsOneWidget);
    expect(find.text('Ke Halaman Tujuan'), findsOneWidget);

    await tester.tap(find.text('Ke Halaman Tujuan'));
    await tester.pumpAndSettle();

    expect(find.text('Halaman Tujuan Berhasil Dibuka'), findsOneWidget);
    expect(find.text('Kembali ke Halaman Utama'), findsOneWidget);

    await tester.tap(find.text('Kembali ke Halaman Utama'));
    await tester.pumpAndSettle();

    expect(find.text('Aplikasi Navigasi Flutter'), findsOneWidget);
  });
}
