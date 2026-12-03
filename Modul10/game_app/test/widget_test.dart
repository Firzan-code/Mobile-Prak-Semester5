import 'package:flutter_test/flutter_test.dart';
import 'package:game_app/model/detailgame.dart';
import 'package:game_app/model/game.dart';

void main() {
  test('Game.fromJson memetakan key JSON ke properti', () {
    final game = Game.fromJson({
      'id': 452,
      'title': 'Call Of Duty: Warzone',
      'thumbnail': 'https://www.freetogame.com/g/452/thumbnail.jpg',
      'short_description': 'A standalone free-to-play battle royale',
      'game_url': 'https://www.freetogame.com/open/call-of-duty-warzone',
      'genre': 'Shooter',
      'platform': 'PC (Windows)',
      'publisher': 'Activision',
      'developer': 'Infinity Ward',
      'release_date': '2020-03-10',
      'freetogame_profile_url':
          'https://www.freetogame.com/call-of-duty-warzone',
    });
    expect(game.id, 452);
    expect(game.genre, 'Shooter');
    expect(game.releaseDate, '2020-03-10');
  });

  test('DetailGame.fromJson (json_serializable) + nested object', () {
    final detail = DetailGame.fromJson({
      'id': 452,
      'title': 'Call Of Duty: Warzone',
      'thumbnail': 't.jpg',
      'status': 'Live',
      'short_description': 's',
      'description': 'd',
      'game_url': 'u',
      'genre': 'Shooter',
      'platform': 'Windows',
      'publisher': 'Activision',
      'developer': 'Infinity Ward',
      'release_date': '2020-03-10',
      'freetogame_profile_url': 'p',
      'minimum_system_requirements': {
        'os': 'Windows 7 64-Bit',
        'processor': 'Intel Core i3-4340',
        'memory': '8GB RAM',
        'graphics': 'NVIDIA GeForce GTX 670',
        'storage': null,
      },
      'screenshots': [
        {'id': 1, 'image': 'a.jpg'},
        {'id': 2, 'image': 'b.jpg'},
      ],
    });
    expect(detail.minimum_system_requirements!.memory, '8GB RAM');
    expect(detail.minimum_system_requirements!.storage, '-');
    expect(detail.screenshots.length, 2);
    expect(detail.toJson()['screenshots'][1]['image'], 'b.jpg');
  });

  test('DetailGame aman untuk game tanpa system requirements', () {
    final detail = DetailGame.fromJson({
      'id': 1, 'title': 'x', 'thumbnail': 't', 'status': 'Live',
      'short_description': 's', 'description': 'd', 'game_url': 'u',
      'genre': 'MMORPG', 'platform': 'Web Browser', 'publisher': 'p',
      'developer': 'd', 'release_date': '2020-01-01',
      'freetogame_profile_url': 'p',
    });
    expect(detail.minimum_system_requirements, isNull);
    expect(detail.screenshots, isEmpty);
  });
}
