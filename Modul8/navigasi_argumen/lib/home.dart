import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:flutter/foundation.dart';
import 'package:http/http.dart' as http;
import 'screen_arguments.dart';
import 'tujuan.dart';

class Home extends StatefulWidget {
  const Home({super.key});

  @override
  State<Home> createState() => _HomeState();
}

class _HomeState extends State<Home> {
  String? title;
  String? thumbnail;
  String? shortDescription;
  String? description;
  String? genre;
  String? platform;
  String? release;
  String? cover;
  String? gameid;
  String? publisher;
  bool isLoading = true;

  String _formatImageUrl(String url) {
    if (kIsWeb && url.isNotEmpty) {
      return 'https://wsrv.nl/?url=' + Uri.encodeComponent(url);
    }
    return url;
  }

  Future<void> getGame(String id) async {
    setState(() {
      isLoading = true;
    });
    try {
      final response = await http.get(
        Uri.parse('https://www.freetogame.com/api/game?id=' + id),
      );
      if (response.statusCode == 200) {
        final Map<String, dynamic> results = jsonDecode(response.body);
        setState(() {
          gameid = id;
          title = results['title'] as String?;
          thumbnail = results['thumbnail'] as String?;
          shortDescription = results['short_description'] as String?;
          description = results['description'] as String?;
          genre = results['genre'] as String?;
          platform = results['platform'] as String?;
          publisher = results['publisher'] as String?;
          release = results['release_date'] as String?;
          if (results['screenshots'] != null &&
              (results['screenshots'] as List).isNotEmpty) {
            cover = results['screenshots'][0]['image'] as String?;
          } else {
            cover = thumbnail;
          }
          isLoading = false;
        });
      }
    } catch (e) {
      setState(() {
        isLoading = false;
      });
    }
  }

  @override
  void initState() {
    super.initState();
    getGame('475'); // Default game ID: 475 (Genshin Impact)
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color(0xFF0081c9),
      body: SafeArea(
        child: Center(
          child: isLoading || gameid == null
              ? const CircularProgressIndicator(color: Colors.white)
              : SingleChildScrollView(
                  child: Center(
                    child: Container(
                      width: 350,
                      margin: const EdgeInsets.symmetric(horizontal: 16, vertical: 20),
                      child: GestureDetector(
                        onTap: () {
                          Navigator.pushNamed(
                            context,
                            Tujuan.routeName,
                            arguments: ScreenArguments(
                              cover ?? '',
                              title ?? '',
                              description ?? '',
                              shortDescription ?? '',
                            ),
                          );
                        },
                        child: Container(
                          padding: const EdgeInsets.all(16),
                          decoration: BoxDecoration(
                            color: Colors.white,
                            borderRadius: BorderRadius.circular(16),
                            boxShadow: const [
                              BoxShadow(
                                color: Colors.black26,
                                blurRadius: 10,
                                offset: Offset(0, 4),
                              ),
                            ],
                          ),
                          child: Column(
                            mainAxisSize: MainAxisSize.min,
                            children: [
                              ClipRRect(
                                borderRadius: BorderRadius.circular(10),
                                child: Image.network(
                                  _formatImageUrl(thumbnail ?? ''),
                                  height: 180,
                                  width: double.infinity,
                                  fit: BoxFit.cover,
                                  errorBuilder: (context, error, stackTrace) =>
                                      Container(
                                    height: 180,
                                    color: Colors.grey[300],
                                    alignment: Alignment.center,
                                    child: const Icon(Icons.broken_image, size: 60, color: Colors.grey),
                                  ),
                                ),
                              ),
                              const SizedBox(height: 15),
                              Text(
                                title ?? '',
                                style: const TextStyle(
                                  fontSize: 22,
                                  fontWeight: FontWeight.bold,
                                  color: Color(0xFF002F48),
                                ),
                                textAlign: TextAlign.center,
                              ),
                              const SizedBox(height: 12),
                              Row(
                                mainAxisAlignment: MainAxisAlignment.spaceAround,
                                children: [
                                  Column(
                                    crossAxisAlignment: CrossAxisAlignment.start,
                                    children: [
                                      Text('Genre: ' + (genre ?? '-'), style: const TextStyle(fontSize: 13)),
                                      const SizedBox(height: 4),
                                      Text('Platform: ' + (platform ?? '-'), style: const TextStyle(fontSize: 13)),
                                    ],
                                  ),
                                  Column(
                                    crossAxisAlignment: CrossAxisAlignment.start,
                                    children: [
                                      Text('Publisher: ' + (publisher ?? '-'), style: const TextStyle(fontSize: 13)),
                                      const SizedBox(height: 4),
                                      Text('Release: ' + (release ?? '-'), style: const TextStyle(fontSize: 13)),
                                    ],
                                  ),
                                ],
                              ),
                            ],
                          ),
                        ),
                      ),
                    ),
                  ),
                ),
        ),
      ),
    );
  }
}
