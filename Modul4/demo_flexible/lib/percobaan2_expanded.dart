import 'package:flutter/material.dart';

class Percobaan2Expanded extends StatelessWidget {
  const Percobaan2Expanded({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Expanded',
      debugShowCheckedModeBanner: false,
      home: Scaffold(
        appBar: AppBar(
          title: const Text('Expanded'),
        ),
        body: Column(
          children: [
            _kotakUji(Colors.amber, 150, 'Normal'),
            Flexible(
              fit: FlexFit.loose,
              flex: 1,
              child: _kotakUji(Colors.green, 100, 'Flexible'),
            ),
            Expanded(
              flex: 2,
              child: _kotakUji(Colors.blue, 250, 'Expanded'),
            ),
          ],
        ),
      ),
    );
  }
}

Container _kotakUji(Color warna, double tinggi, String teks) {
  return Container(
    width: double.infinity,
    height: tinggi,
    color: warna,
    alignment: const Alignment(0.0, 0.0),
    child: Text(
      teks,
      style: const TextStyle(fontSize: 30, color: Colors.white),
    ),
  );
}
