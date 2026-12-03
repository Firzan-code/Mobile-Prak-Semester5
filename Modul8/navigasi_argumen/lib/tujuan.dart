import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter/foundation.dart';
import 'screen_arguments.dart';

class Tujuan extends StatelessWidget {
  const Tujuan({super.key});

  static const routeName = '/extractArguments';

  String _formatImageUrl(String url) {
    if (kIsWeb && url.isNotEmpty) {
      return 'https://wsrv.nl/?url=' + Uri.encodeComponent(url);
    }
    return url;
  }

  @override
  Widget build(BuildContext context) {
    SystemChrome.setSystemUIOverlayStyle(
      const SystemUiOverlayStyle(statusBarColor: Colors.transparent),
    );

    final rawArgs = ModalRoute.of(context)?.settings.arguments;
    final args = rawArgs is ScreenArguments
        ? rawArgs
        : ScreenArguments(
            'https://www.freetogame.com/g/475/genshin-impact-1.jpg',
            'Genshin Impact',
            'If you have been looking for a game to scratch that open-world action RPG itch, one with perhaps a bit of Asian flair, then you are going to want to check out miHoYo free-to-play anime-style action RPG Genshin Impact. Set in the world of Teyvat, Genshin Impact takes players across the fantasy continent exploring its various regions and unlocking secrets.',
            'A free-to-play open-world action RPG.',
          );

    return Scaffold(
      backgroundColor: const Color(0xFFF94A29),
      body: SafeArea(
        child: Center(
          child: SingleChildScrollView(
            child: Center(
              child: Container(
                width: 350,
                margin: const EdgeInsets.symmetric(horizontal: 16, vertical: 20),
                child: Column(
                  mainAxisAlignment: MainAxisAlignment.center,
                  children: [
                    Container(
                      padding: const EdgeInsets.all(16),
                      decoration: BoxDecoration(
                        color: const Color(0xFFF4F8FB),
                        borderRadius: BorderRadius.circular(12),
                        boxShadow: const [
                          BoxShadow(
                            color: Colors.black26,
                            blurRadius: 10,
                            offset: Offset(0, 4),
                          ),
                        ],
                      ),
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          ClipRRect(
                            borderRadius: BorderRadius.circular(10),
                            child: Image.network(
                              _formatImageUrl(args.cover),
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
                            args.title,
                            style: const TextStyle(
                              fontSize: 20,
                              fontWeight: FontWeight.bold,
                              color: Color.fromARGB(255, 0, 47, 72),
                            ),
                          ),
                          const SizedBox(height: 10),
                          Text(
                            args.description,
                            style: const TextStyle(
                              fontSize: 13,
                              height: 1.5,
                              color: Color.fromARGB(255, 0, 47, 72),
                            ),
                            textAlign: TextAlign.justify,
                          ),
                        ],
                      ),
                    ),
                    const SizedBox(height: 25),
                    Row(
                      mainAxisSize: MainAxisSize.min,
                      children: [
                        GestureDetector(
                          onTap: () {
                            Navigator.pop(context);
                          },
                          child: Container(
                            decoration: BoxDecoration(
                              color: const Color(0xFF0081c9),
                              borderRadius: BorderRadius.circular(8),
                              boxShadow: const [
                                BoxShadow(
                                  color: Colors.black26,
                                  blurRadius: 6,
                                  offset: Offset(0, 3),
                                ),
                              ],
                            ),
                            padding: const EdgeInsets.symmetric(
                              vertical: 10,
                              horizontal: 20,
                            ),
                            child: const Row(
                              children: [
                                Icon(
                                  Icons.arrow_back_ios_outlined,
                                  size: 15,
                                  color: Color(0xFFF4F8FB),
                                ),
                                SizedBox(width: 6),
                                Text(
                                  'Kembali ke game',
                                  style: TextStyle(
                                    fontSize: 15,
                                    fontWeight: FontWeight.w600,
                                    color: Color(0xFFF4F8FB),
                                  ),
                                ),
                              ],
                            ),
                          ),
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
    );
  }
}
