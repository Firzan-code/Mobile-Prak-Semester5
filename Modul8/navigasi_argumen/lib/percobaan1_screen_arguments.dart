import 'package:flutter/material.dart';

class SimpleScreenArguments {
  final String title;
  final String subtitle;
  final String description;

  SimpleScreenArguments(this.title, this.subtitle, this.description);
}

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Percobaan Modul 8',
      debugShowCheckedModeBanner: false,
      initialRoute: '/',
      routes: {
        '/': (context) => const HomePercobaan(),
        TujuanPercobaan.routeName: (context) => const TujuanPercobaan(),
      },
    );
  }
}

class HomePercobaan extends StatelessWidget {
  const HomePercobaan({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Halaman Home')),
      body: Center(
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            const Text(
              'Ini halaman Home',
              style: TextStyle(fontSize: 24),
            ),
            const SizedBox(height: 15),
            OutlinedButton(
              onPressed: () {
                final args = SimpleScreenArguments(
                  'Judul Game',
                  'Genre: Action',
                  'Ini adalah deskripsi singkat dari game.',
                );
                Navigator.pushNamed(
                  context,
                  TujuanPercobaan.routeName,
                  arguments: args,
                );
              },
              child: const Text('Ke Halaman Tujuan'),
            ),
          ],
        ),
      ),
    );
  }
}

class TujuanPercobaan extends StatelessWidget {
  const TujuanPercobaan({super.key});

  static const routeName = '/tujuan';

  @override
  Widget build(BuildContext context) {
    final args =
        ModalRoute.of(context)?.settings.arguments as SimpleScreenArguments;

    return Scaffold(
      appBar: AppBar(title: const Text('Halaman Tujuan')),
      body: Padding(
        padding: const EdgeInsets.all(20),
        child: Center(
          child: Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.center,
            children: [
              Text(
                args.title,
                style: const TextStyle(
                  fontSize: 24,
                  fontWeight: FontWeight.bold,
                ),
              ),
              const SizedBox(height: 10),
              Text(
                args.subtitle,
                style: const TextStyle(
                  fontSize: 18,
                  fontStyle: FontStyle.italic,
                ),
              ),
              const SizedBox(height: 10),
              Text(
                args.description,
                style: const TextStyle(fontSize: 16),
              ),
              const SizedBox(height: 15),
              OutlinedButton(
                onPressed: () {
                  Navigator.pop(context);
                },
                child: const Text('Kembali ke Home'),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
