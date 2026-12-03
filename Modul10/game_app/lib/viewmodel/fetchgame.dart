import 'dart:convert';

import 'package:flutter/foundation.dart';
import 'package:game_app/model/game.dart';
import 'package:http/http.dart' as http;

/// Mengambil daftar game dari API FreeToGame lalu mengubahnya menjadi `List<Game>`.
Future<List<Game>> fetchGames() async {
  final response =
      await http.get(Uri.parse('https://www.freetogame.com/api/games'));

  if (response.statusCode == 200) {
    final List<dynamic> jsonData = json.decode(response.body);
    return jsonData.map((item) => Game.fromJson(item)).toList();
  } else {
    throw Exception('Gagal mengambil data game');
  }
}

/// Mengambil detail satu game berdasarkan id, dikembalikan sebagai Map JSON.
Future<Map<String, dynamic>> fetchDataFromAPI(int idGame) async {
  final response = await http
      .get(Uri.parse('https://www.freetogame.com/api/game?id=$idGame'));

  if (response.statusCode == 200) {
    final jsonData = json.decode(response.body);
    if (jsonData != null && jsonData is Map<String, dynamic>) {
      return jsonData;
    } else {
      throw Exception('Data dari API tidak sesuai dengan yang diharapkan');
    }
  } else {
    throw Exception('Gagal mengambil data dari API');
  }
}

/// Gambar dari freetogame.com tidak bisa dirender canvas Flutter Web tanpa
/// header CORS, jadi khusus Web dialirkan lewat proxy gambar wsrv.nl.
/// Di Android/Windows URL asli dipakai langsung.
String imageUrl(String url) {
  if (kIsWeb && url.isNotEmpty) {
    return 'https://wsrv.nl/?url=${Uri.encodeComponent(url)}';
  }
  return url;
}
