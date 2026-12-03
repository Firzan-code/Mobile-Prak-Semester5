import 'package:flutter_test/flutter_test.dart';
import 'package:demo_listview_builder/main.dart';

void main() {
  testWidgets('App renders correctly smoke test', (WidgetTester tester) async {
    await tester.pumpWidget(const MyApp());
    expect(find.text('Daftar Game - FreeToGame API'), findsOneWidget);
  });
}
