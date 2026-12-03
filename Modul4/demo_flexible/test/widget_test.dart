import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:demo_flexible/main.dart';

void main() {
  testWidgets('Control Bar pemutar musik menampilkan tema gelap dan 5 ikon putih',
      (WidgetTester tester) async {
    await tester.pumpWidget(const MyApp());

    final materialApp = tester.widget<MaterialApp>(find.byType(MaterialApp));
    expect(materialApp.theme?.brightness, Brightness.dark);

    expect(find.text('Pemutar Musik'), findsOneWidget);
    expect(find.byIcon(Icons.shuffle), findsOneWidget);
    expect(find.byIcon(Icons.skip_previous), findsOneWidget);
    expect(find.byIcon(Icons.play_circle_fill), findsOneWidget);
    expect(find.byIcon(Icons.skip_next), findsOneWidget);
    expect(find.byIcon(Icons.repeat), findsOneWidget);

    for (final icon in [
      Icons.shuffle,
      Icons.skip_previous,
      Icons.play_circle_fill,
      Icons.skip_next,
      Icons.repeat,
    ]) {
      final widget = tester.widget<Icon>(find.byIcon(icon));
      expect(widget.color, Colors.white);
    }
  });

  testWidgets(
      '4 tombol menggunakan Expanded dan tombol Play menggunakan Flexible(flex: 2, tight)',
      (WidgetTester tester) async {
    await tester.pumpWidget(const MyApp());

    // Terdapat 4 widget Expanded untuk Shuffle, Previous, Next, Repeat
    expect(find.byType(Expanded), findsNWidgets(4));

    // Tombol Play dibungkus Flexible dengan flex: 2 dan fit: FlexFit.tight
    final playFlexible = tester.widget<Flexible>(
      find.ancestor(
        of: find.byIcon(Icons.play_circle_fill),
        matching: find.byType(Flexible),
      ),
    );
    expect(playFlexible.flex, 2);
    expect(playFlexible.fit, FlexFit.tight);

    // Ruang alokasi tombol Play lebih lebar dibanding tombol samping
    final shuffleSize = tester.getSize(find.byIcon(Icons.shuffle));
    final playSize = tester.getSize(find.byIcon(Icons.play_circle_fill));
    expect(playSize.width, greaterThan(shuffleSize.width));
  });
}
