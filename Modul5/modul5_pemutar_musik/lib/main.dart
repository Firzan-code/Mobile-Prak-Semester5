import 'package:flutter/material.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'Tugas Praktikum Modul 5',
      theme: ThemeData.dark(),
      home: const HalamanPemutarMusik(),
    );
  }
}

class HalamanPemutarMusik extends StatelessWidget {
  const HalamanPemutarMusik({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
        appBar: AppBar(
        title: const Text('Sedang memutar'),
        centerTitle: true,
      ),
      body: Center(
        child: Card(
          elevation: 4, 
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(12), 
          ),
          child: Padding(
            padding: const EdgeInsets.all(12), 
            child: Column(
              mainAxisSize: MainAxisSize.min, 
              children: [
                const Icon(
                  Icons.album,
                  size: 150,
                  color: Colors.blueGrey,
                ),
                const SizedBox(height: 20),
                Row(
                  mainAxisSize: MainAxisSize.min, 
                  children: [
                    Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: const [
                        Text(
                          "Disini ada musik",
                          style: TextStyle(
                            fontSize: 22,
                            fontWeight: FontWeight.bold,
                          ),
                        ),
                        SizedBox(height: 5),
                        Text(
                          "Disini nama artis",
                          style: TextStyle(
                            fontSize: 16,
                            color: Colors.grey,
                          ),
                        ),
                      ],
                    ),
                    const SizedBox(width: 40), 
                    const Icon(
                      Icons.favorite_border,
                      color: Colors.red,
                      size: 35,
                    ),
                  ],
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}