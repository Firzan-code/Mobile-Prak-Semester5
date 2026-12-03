import 'package:flutter/material.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Alignment',
      home: Scaffold(
        body: SafeArea(
          child: Padding(
            padding: const EdgeInsets.only(top: 40.0),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.center,
              children: [
                const Text(
                  'Malang',
                  style: TextStyle(
                    fontSize: 28,
                  ),
                ),
                const Text(
                  '25°',
                  style: TextStyle(
                    fontSize: 80,
                    fontWeight: FontWeight.w400,
                  ),
                ),
                const SizedBox(height: 40),
                Row(
                  mainAxisAlignment: MainAxisAlignment.spaceEvenly,
                children: [
                  _buildWeatherItem('Minggu', Icons.sunny, '20°C'),
                  _buildWeatherItem('Senin', Icons.cloudy_snowing, '23°C'),
                  _buildWeatherItem('Selasa', Icons.cloud, '22°C'),
                ],
              ),
            ],
          ),
        ),
      ),
    );
  }

  Widget _buildWeatherItem(String day, IconData icon, String temp) {
    return Column(
      children: [
        Text(
          day,
          style: const TextStyle(fontSize: 14),
        ),
        const SizedBox(height: 8),
        Icon(icon, size: 32),
        const SizedBox(height: 8),
        Text(
          temp,
          style: const TextStyle(fontSize: 14),
        ),
      ],
    );
  }
}
