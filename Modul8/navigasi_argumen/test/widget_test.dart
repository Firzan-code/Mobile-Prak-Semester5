import 'package:flutter_test/flutter_test.dart';
import 'package:flutter/material.dart';
import 'package:navigasi_argumen/screen_arguments.dart';
import 'package:navigasi_argumen/tujuan.dart';

void main() {
  testWidgets('Test Halaman Tujuan argumen display', (WidgetTester tester) async {
    final testArgs = ScreenArguments(
      'https://example.com/cover.jpg',
      'Test Game Title',
      'This is a comprehensive test description for the game.',
      'Short desc',
    );

    await tester.pumpWidget(
      MaterialApp(
        routes: {
          Tujuan.routeName: (context) => const Tujuan(),
        },
        home: Builder(
          builder: (context) => ElevatedButton(
            onPressed: () {
              Navigator.pushNamed(
                context,
                Tujuan.routeName,
                arguments: testArgs,
              );
            },
            child: const Text('Go'),
          ),
        ),
      ),
    );

    await tester.tap(find.text('Go'));
    await tester.pumpAndSettle();

    expect(find.text('Test Game Title'), findsOneWidget);
    expect(find.text('Kembali ke game'), findsOneWidget);

    await tester.tap(find.text('Kembali ke game'));
    await tester.pumpAndSettle();

    expect(find.text('Go'), findsOneWidget);
  });
}
