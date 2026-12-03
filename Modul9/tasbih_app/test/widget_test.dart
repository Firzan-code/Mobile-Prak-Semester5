import 'package:flutter_test/flutter_test.dart';
import 'package:flutter/material.dart';
import 'package:tasbih_app/main.dart';

void main() {
  testWidgets('Tasbih Digital test increment and reset', (WidgetTester tester) async {
    await tester.pumpWidget(const MyApp());

    expect(find.text('0'), findsWidgets);

    // Tap fingerprint icon to increment
    await tester.tap(find.byIcon(Icons.fingerprint));
    await tester.pumpAndSettle();

    expect(find.text('1'), findsWidgets);

    // Tap reset button
    await tester.tap(find.byIcon(Icons.refresh_outlined));
    await tester.pumpAndSettle();

    expect(find.text('0'), findsWidgets);
  });
}
