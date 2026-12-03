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
      home: Scaffold(
        appBar: AppBar(
          title: const Text("Praktikum Flutter"),
          centerTitle: true,
        ),
        body: const GridExample(),
      ),
    );
  }
}

class GridExample extends StatelessWidget {
  const GridExample({super.key});

  @override
  Widget build(BuildContext context) {
    return Center(
      child: Column(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          // Baris pertama
          Row(
            mainAxisAlignment: MainAxisAlignment.center,
            children: const [
              CustomBox(
                color: Colors.yellow,
                label: "Home",
                icon: Icons.home,
              ),
              SizedBox(width: 16),
              CustomBox(
                color: Color.fromARGB(255, 240, 10, 10),
                label: "Search",
                icon: Icons.search,
              ),
            ],
          ),
          const SizedBox(height: 16),
          // Baris kedua
          Row(
            mainAxisAlignment: MainAxisAlignment.center,
            children: const [
              CustomBox(
                color: Colors.indigo,
                label: "Favorite",
                icon: Icons.favorite,
              ),
              SizedBox(width: 16),
              CustomBox(
                color: Colors.green,
                label: "Settings",
                icon: Icons.settings,
              ),
            ],
          ),
        ],
      ),
    );
  }
}

class CustomBox extends StatelessWidget {
  final Color color;
  final String label;
  final IconData icon;

  const CustomBox({
    super.key,
    required this.color,
    required this.label,
    required this.icon,
  });

  @override
  Widget build(BuildContext context) {
    return Column(
      children: [
        Container(
          width: 100,
          height: 100,
          decoration: BoxDecoration(
            color: color,
            borderRadius: BorderRadius.circular(12),
          ),
          child: Icon(
            icon,
            color: Colors.red,
            size: 40,
          ),
        ),
        const SizedBox(height: 8),
        Text(label),
      ],
    );
  }
}
