import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:get/get.dart';
import 'package:tasbih_getx/main.dart';
import 'package:tasbih_getx/viewmodel/tasbih_controller.dart';

void main() {
  tearDown(Get.reset);

  test('Controller: increment berhenti di 33 dan progress 100%', () {
    final c = TasbihController();
    for (var i = 0; i < 40; i++) {
      c.incrementCounter();
    }
    expect(c.counter.value, 33);
    expect(c.progress.value, 100);
    c.resetCounter();
    expect(c.counter.value, 0);
    expect(c.progress.value, 0);
  });

  testWidgets('UI: tap fingerprint menaikkan angka, reset kembali 0',
      (tester) async {
    await tester.binding.setSurfaceSize(const Size(500, 1000));
    await tester.pumpWidget(const MyApp());
    expect(find.text('0'), findsOneWidget);

    for (var i = 0; i < 11; i++) {
      await tester.tap(find.byIcon(Icons.fingerprint));
    }
    await tester.pump();
    expect(find.text('11'), findsOneWidget);
    final bar = tester.widget<LinearProgressIndicator>(
        find.byType(LinearProgressIndicator));
    expect(bar.value, closeTo(11 / 33, 1e-9));

    await tester.tap(find.byIcon(Icons.refresh_outlined));
    await tester.pump();
    expect(find.text('0'), findsOneWidget);
  });
}
