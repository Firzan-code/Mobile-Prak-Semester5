import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

doc = docx.Document()
for section in doc.sections:
    section.top_margin = Inches(1.18)    # 3 cm
    section.bottom_margin = Inches(1.18) # 3 cm
    section.left_margin = Inches(1.57)   # 4 cm
    section.right_margin = Inches(1.18)  # 3 cm
    section.different_first_page_header_footer = True
    hdr = section.header
    hp = hdr.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hrun = hp.add_run("Laporan Praktikum Pemrograman Mobile — Modul X")
    hrun.font.name = "Times New Roman"; hrun.font.size = Pt(9); hrun.italic = True
    hrun.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
    pBdr = OxmlElement('w:pBdr')
    bot = OxmlElement('w:bottom')
    bot.set(qn('w:val'), 'single'); bot.set(qn('w:sz'), '4'); bot.set(qn('w:space'), '3'); bot.set(qn('w:color'), 'CCCCCC')
    pBdr.append(bot); hp._p.get_or_add_pPr().append(pBdr)
    ftr = section.footer
    fp = ftr.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    fr1 = fp.add_run("Halaman "); fr1.font.name = "Times New Roman"; fr1.font.size = Pt(9); fr1.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
    fld = OxmlElement('w:fldSimple'); fld.set(qn('w:instr'), 'PAGE'); fp._p.append(fld)

def set_para_font(p, font_name="Times New Roman", font_size=12, bold=False, italic=False, color=None, space_after=6, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.LEFT):
    p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = line_spacing
    for run in p.runs:
        run.font.name = font_name
        run.font.size = Pt(font_size)
        if bold: run.bold = True
        if italic: run.italic = True
        if color: run.font.color.rgb = color

def heading(text):
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(12); p.paragraph_format.keep_with_next = True
    p.add_run(text); set_para_font(p, font_size=13, bold=True, space_after=6, align=WD_ALIGN_PARAGRAPH.LEFT)

def sub(text):
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(8); p.paragraph_format.keep_with_next = True
    p.add_run(text); set_para_font(p, font_size=12, bold=True, space_after=4, align=WD_ALIGN_PARAGRAPH.LEFT)

def para(text):
    p = doc.add_paragraph(); p.add_run(text)
    set_para_font(p, font_size=12, space_after=6, align=WD_ALIGN_PARAGRAPH.JUSTIFY)

def titled(title, desc, bullet=False):
    if bullet:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.22)
        p.paragraph_format.first_line_indent = Inches(-0.15)
        r = p.add_run("• " + title + ": "); r.bold = True
        p.add_run(desc)
        set_para_font(p, font_size=12, space_after=6, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
    else:
        pt = doc.add_paragraph()
        pt.paragraph_format.space_before = Pt(6)
        pt.paragraph_format.keep_with_next = True
        pt.add_run(title)
        set_para_font(pt, font_size=12, bold=True, space_after=2, align=WD_ALIGN_PARAGRAPH.LEFT)
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.22)
        p.add_run(desc)
        set_para_font(p, font_size=12, space_after=6, align=WD_ALIGN_PARAGRAPH.JUSTIFY)

def code(text):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pPr = p._p.get_or_add_pPr(); shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), 'F4F4F4'); pPr.append(shd)
    p.paragraph_format.left_indent = Inches(0.10); p.paragraph_format.right_indent = Inches(0.10)
    p.paragraph_format.space_before = Pt(2)
    r = p.add_run(text.strip("\n")); r.font.name = "Consolas"; r.font.size = Pt(8)
    r._element.rPr.rFonts.set(qn('w:eastAsia'), 'Consolas')
    p.paragraph_format.space_after = Pt(8); p.paragraph_format.line_spacing = 1.05

def image(path, caption, width=2.6):
    if not os.path.exists(path):
        print("MISSING", path); return
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(4); p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(path, width=Inches(width))
    c = doc.add_paragraph(); c.add_run(caption)
    set_para_font(c, font_size=10, italic=True, space_after=14, align=WD_ALIGN_PARAGRAPH.CENTER)

def table(rows, widths=None):
    t = doc.add_table(rows=len(rows), cols=len(rows[0])); t.style = 'Table Grid'
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            cell = t.cell(i, j); cell.text = ""
            r = cell.paragraphs[0].add_run(val); r.font.name = "Times New Roman"; r.font.size = Pt(10.5)
            if i == 0: r.bold = True
            if widths: cell.width = Inches(widths[j])
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

def cover(modul, judul, tugas):
    p = doc.add_paragraph(); p.add_run("LAPORAN PRAKTIKUM\nPEMROGRAMAN MOBILE")
    set_para_font(p, font_size=16, bold=True, space_after=12, align=WD_ALIGN_PARAGRAPH.CENTER)
    p = doc.add_paragraph(); p.add_run(modul + "\n" + judul)
    set_para_font(p, font_size=13, bold=True, space_after=18, align=WD_ALIGN_PARAGRAPH.CENTER)
    p = doc.add_paragraph(); p.add_run("TUGAS:\n" + tugas)
    set_para_font(p, font_size=12, bold=True, space_after=24, align=WD_ALIGN_PARAGRAPH.CENTER)
    logo_path = r"C:\Users\Zann\OneDrive\Dokumen\Semester 5\Mobile Prak\uin_logo.png"
    if os.path.exists(logo_path):
        p_logo = doc.add_paragraph(); p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(6); p_logo.paragraph_format.space_after = Pt(24)
        p_logo.add_run().add_picture(logo_path, width=Inches(2.1))
    p = doc.add_paragraph(); p.add_run("Disusun Oleh:\n")
    set_para_font(p, font_size=12, space_after=6, align=WD_ALIGN_PARAGRAPH.CENTER)
    p = doc.add_paragraph(); r1 = p.add_run("SAFRI FIRZAN SURURI\n"); r1.bold = True
    p.add_run("NIM. 240605110084\nKelas: Praktikum Mobile A")
    set_para_font(p, font_size=12, space_after=40, align=WD_ALIGN_PARAGRAPH.CENTER)
    p = doc.add_paragraph()
    p.add_run("PROGRAM STUDI TEKNIK INFORMATIKA\nFAKULTAS SAINS DAN TEKNOLOGI\nUNIVERSITAS ISLAM NEGERI MAULANA MALIK IBRAHIM MALANG\n2026")
    set_para_font(p, font_size=13, bold=True, space_after=0, align=WD_ALIGN_PARAGRAPH.CENTER)
    doc.add_page_break()

def save(base_dir, n):
    out = os.path.join(base_dir, f"240605110084_Safri Firzan Sururi_Mobile Prak_Modul {n}.docx")
    doc.save(out); print("Successfully generated DOCX:", out)
    alt = os.path.join(base_dir, f"Laporan_Modul_{n:02d}.docx")
    doc.save(alt); print("Successfully generated copy DOCX:", alt)

base_dir = r"C:\Users\Zann\OneDrive\Dokumen\Semester 5\Mobile Prak\Modul10"

cover("MODUL X", "DESAIN GUI, NAVIGASI, DAN INTEGRASI API\nDENGAN JSON SERIALIZATION",
      "APLIKASI GAME STORE (game_app) BERBASIS API FREETOGAME\nDENGAN POLA MVVM, NAMED ROUTE, DAN JSON_SERIALIZABLE")

heading("10.1. TUJUAN PRAKTIKUM")
for t in [
    "1. Mampu merancang antarmuka (GUI) aplikasi Flutter yang terdiri dari halaman daftar (Home) dan halaman detail (Detail).",
    "2. Mampu menerapkan navigasi antar halaman menggunakan Named Route serta mengirim argumen (id game) melalui Navigator.pushNamed().",
    "3. Mampu mengambil data dari REST API (FreeToGame) menggunakan paket http dan menampilkannya dengan FutureBuilder.",
    "4. Memahami serialisasi JSON secara manual (Game.fromJson) dan otomatis menggunakan json_annotation, json_serializable, dan build_runner.",
    "5. Mampu menyusun struktur proyek dengan pola MVVM (model, view, viewmodel) agar kode rapi dan mudah dikembangkan.",
]:
    p = doc.add_paragraph(); p.add_run(t)
    set_para_font(p, font_size=12, space_after=4, align=WD_ALIGN_PARAGRAPH.JUSTIFY)

heading("10.2. LANGKAH KERJA")
for title, desc in [
    ("1. Membuat Proyek dan Menambahkan Dependensi",
     "Membuat proyek baru dengan perintah flutter create game_app, lalu menambahkan dependensi http, json_annotation, dan readmore, serta dev_dependencies build_runner dan json_serializable pada pubspec.yaml."),
    ("2. Menyusun Struktur Folder MVVM",
     "Membuat tiga folder di dalam lib/, yaitu model/ (struktur data), view/ (tampilan Home dan Detail), dan viewmodel/ (logika pengambilan data dari API)."),
    ("3. Membuat Model Game (Serialisasi Manual)",
     "Membuat kelas Game pada lib/model/game.dart beserta factory Game.fromJson() yang memetakan key JSON (id, title, thumbnail, genre, dan lainnya) ke properti objek secara manual."),
    ("4. Membuat ViewModel fetchgame.dart",
     "Membuat fungsi fetchGames() yang memanggil endpoint https://www.freetogame.com/api/games dan fungsi fetchDataFromAPI(idGame) yang memanggil endpoint /api/game?id=... untuk data detail."),
    ("5. Membuat Halaman Home",
     "Membuat StatefulWidget Home yang berisi search bar (TextField membulat) dan FutureBuilder + ListView.builder untuk menampilkan maksimal 25 game. Setiap item berupa Card + ListTile (thumbnail, judul, genre). Saat item ditekan, aplikasi berpindah ke route '/detail' sambil membawa game.id."),
    ("6. Membuat Model DetailGame (Serialisasi Otomatis)",
     "Membuat kelas MinimumSystemRequirements, Screenshot, dan DetailGame dengan anotasi @JsonSerializable() pada lib/model/detailgame.dart, kemudian menjalankan dart run build_runner build --delete-conflicting-outputs untuk menghasilkan detailgame.g.dart."),
    ("7. Membuat Halaman Detail dan Mendaftarkan Route",
     "Membuat StatelessWidget Detail dengan header gambar + tombol back, kartu Minimum System Requirements, tiga screenshot yang dapat digulir horizontal, dan deskripsi ReadMoreText. Route '/detail' didaftarkan di main.dart dan membaca argumen melalui ModalRoute.of(context)!.settings.arguments as int."),
    ("8. Pengujian dan Menjalankan Aplikasi",
     "Menjalankan flutter analyze (0 issues) dan flutter test (unit test model lolos), lalu menjalankan aplikasi dan mengambil screenshot halaman Home, pencarian, dan Detail."),
]:
    titled(title, desc)

heading("10.3. PENJELASAN KODE UTAMA")
sub("a. Pendaftaran Named Route dan Penerimaan Argumen (lib/main.dart)")
code("""
return MaterialApp(
  title: 'Flutter Game Store',
  debugShowCheckedModeBanner: false,
  initialRoute: '/',
  routes: {
    '/': (context) => const Home(),
    '/detail': (context) => Detail(
          gameTerpilih:
              ModalRoute.of(context)!.settings.arguments as int,
        ),
  },
);""")
para("MaterialApp memakai initialRoute '/' sehingga halaman pertama adalah Home. Route '/detail' mengambil argumen yang dikirim dari Home melalui ModalRoute.of(context)!.settings.arguments, lalu di-cast menjadi int (id game) dan diteruskan ke properti gameTerpilih milik widget Detail.")

sub("b. Model Game dengan Serialisasi Manual (lib/model/game.dart)")
code("""
factory Game.fromJson(Map<String, dynamic> json) {
  return Game(
    id: json['id'],
    title: json['title'],
    thumbnail: json['thumbnail'],
    shortDescription: json['short_description'],
    genre: json['genre'],
    // ... properti lainnya
  );
}""")
para("Factory constructor fromJson menerima Map hasil json.decode() dan memetakan setiap key JSON ke properti kelas Game. Cara manual ini mudah dipahami, tetapi harus ditulis ulang setiap kali struktur JSON berubah.")

sub("c. ViewModel Pengambil Data API (lib/viewmodel/fetchgame.dart)")
code("""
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

Future<Map<String, dynamic>> fetchDataFromAPI(int idGame) async {
  final response = await http
      .get(Uri.parse('https://www.freetogame.com/api/game?id=$idGame'));
  ...
}""")
para("fetchGames() mengambil daftar game, mengubah body respons menjadi List, lalu setiap elemennya dikonversi menjadi objek Game. fetchDataFromAPI() mengambil satu game berdasarkan id dan mengembalikan Map JSON yang nantinya diubah oleh DetailGame.fromJson(). Bila status code bukan 200, fungsi melempar Exception yang akan ditangkap oleh FutureBuilder.")

sub("d. Halaman Home: Search Bar, FutureBuilder, dan Navigasi (lib/view/home.dart)")
code("""
FutureBuilder<List<Game>>(
  future: gameList,
  builder: (context, snapshot) {
    if (snapshot.connectionState == ConnectionState.waiting) {
      return const Expanded(child: Center(child: CircularProgressIndicator()));
    }
    final games = snapshot.data!
        .where((g) => g.title.toLowerCase().contains(keyword.toLowerCase()))
        .take(25)
        .toList();
    return Expanded(
      child: ListView.builder(
        itemCount: games.length,
        itemBuilder: (context, index) {
          final game = games[index];
          return GestureDetector(
            onTap: () {
              Navigator.pushNamed(context, '/detail', arguments: game.id);
            },
            child: _listItem(game.thumbnail, game.title, game.genre),
          );
        },
      ),
    );
  },
)""")
para("FutureBuilder menampilkan indikator loading selama data diambil, pesan error bila gagal, dan ListView.builder bila data tersedia. Future disimpan di variabel gameList (diisi pada initState) agar API tidak dipanggil ulang setiap kali halaman di-rebuild saat pengguna mengetik di search bar. Hasil difilter berdasarkan kata kunci lalu dibatasi 25 item. GestureDetector pada setiap item menjalankan Navigator.pushNamed() ke '/detail' dengan arguments berupa game.id.")

sub("e. Model DetailGame dengan json_serializable (lib/model/detailgame.dart)")
code("""
part 'detailgame.g.dart';

@JsonSerializable()
class MinimumSystemRequirements {
  @JsonKey(defaultValue: '-')
  final String os;
  ...
  factory MinimumSystemRequirements.fromJson(Map<String, dynamic> json) =>
      _$MinimumSystemRequirementsFromJson(json);
}

@JsonSerializable(explicitToJson: true)
class DetailGame {
  final int id;
  final String title;
  final String description;
  final MinimumSystemRequirements? minimum_system_requirements;
  @JsonKey(defaultValue: <Screenshot>[])
  final List<Screenshot> screenshots;
  ...
  factory DetailGame.fromJson(Map<String, dynamic> json) =>
      _$DetailGameFromJson(json);
}""")
para("Anotasi @JsonSerializable() menandai kelas yang kode konversinya dibuat otomatis oleh build_runner ke file detailgame.g.dart (fungsi _$DetailGameFromJson, _$DetailGameToJson, dan seterusnya). Nama properti dibuat sama dengan key JSON agar pemetaan berjalan otomatis. Properti minimum_system_requirements dibuat nullable dan diberi @JsonKey(defaultValue: ...) karena game berbasis browser tidak memiliki data requirement, sehingga aplikasi tidak crash dan cukup menampilkan tanda '-'.")

sub("f. Halaman Detail (lib/view/detail.dart)")
code("""
Stack(children: [
  ClipRRect(
    borderRadius: const BorderRadius.only(
        bottomLeft: Radius.circular(25), bottomRight: Radius.circular(25)),
    child: Image.network(imageUrl(game.thumbnail), height: 300, fit: BoxFit.cover),
  ),
  Positioned(
    top: 25, left: 10,
    child: GestureDetector(
      onTap: () => Navigator.pop(context),
      child: ... Icon(Icons.arrow_back_ios_outlined),
    ),
  ),
]),
...
_requirementRow('OS', req?.os ?? '-'),
ListView.separated(
  scrollDirection: Axis.horizontal,
  itemCount: game.screenshots.length.clamp(0, 3),
  itemBuilder: (context, index) => _itemList(game.screenshots[index].image),
  separatorBuilder: (context, index) => const SizedBox(width: 15),
),
ReadMoreText(
  game.description,
  trimLines: 2,
  trimMode: TrimMode.Line,
  trimCollapsedText: 'more',
  trimExpandedText: 'less',
)""")
para("Header memakai Stack sehingga tombol back (Positioned) berada di atas gambar. Navigator.pop() mengembalikan pengguna ke halaman Home. Data requirement ditampilkan dengan helper _requirementRow() berbentuk Row tiga kolom. Screenshot game digulir horizontal dengan ListView.separated (maksimal 3 gambar), dan deskripsi panjang dipotong menjadi 2 baris oleh ReadMoreText yang dapat dibuka dengan menekan 'more' dan ditutup kembali dengan 'less'.")
para("Catatan: saat dijalankan di Flutter Web, gambar dari freetogame.com diblokir kebijakan CORS browser. Fungsi imageUrl() di viewmodel mengalirkan gambar lewat proxy wsrv.nl khusus untuk platform Web, sedangkan di Android/Windows URL asli dipakai langsung.")

heading("10.4. HASIL DAN SCREENSHOT APLIKASI")
para("Aplikasi game_app berhasil dijalankan dan mengambil data langsung dari API FreeToGame. Berikut tampilan hasil aplikasi:")
image(os.path.join(base_dir, "screenshot_home.png"), "Gambar 1. Halaman Home: search bar dan daftar game (Card + ListTile) dari API FreeToGame")
image(os.path.join(base_dir, "screenshot_search.png"), "Gambar 2. Fitur pencarian: daftar game difilter dengan kata kunci \"war\"")
image(os.path.join(base_dir, "screenshot_detail.png"), "Gambar 3. Halaman Detail Overwatch 2: header + tombol back, Minimum System Requirements, screenshot horizontal, dan deskripsi ReadMoreText")
image(os.path.join(base_dir, "screenshot_detail_more.png"), "Gambar 4. Deskripsi ReadMoreText setelah tombol 'more' ditekan (teks terbuka penuh dengan tombol 'less')")
image(os.path.join(base_dir, "screenshot_detail_browser_game.png"), "Gambar 5. Halaman Detail game berbasis browser: requirement kosong ditangani dengan tanda '-' tanpa error")

heading("10.5. KESIMPULAN")
for title, desc in [
    ("Navigasi Named Route dengan Argumen", "Navigator.pushNamed() dengan parameter arguments memudahkan pengiriman data antar halaman. Halaman tujuan membaca data tersebut melalui ModalRoute.of(context)!.settings.arguments sehingga halaman Detail cukup menerima id game lalu mengambil datanya sendiri."),
    ("Integrasi API dan FutureBuilder", "Paket http dipakai untuk melakukan request ke REST API secara asynchronous, sedangkan FutureBuilder secara otomatis menangani tiga kondisi tampilan: loading, error, dan data berhasil dimuat."),
    ("Serialisasi Manual vs Otomatis", "Serialisasi manual (Game.fromJson) cocok untuk model kecil, sedangkan json_serializable + build_runner jauh lebih efisien untuk model bersarang seperti DetailGame karena kode konversi dibuat otomatis dan mengurangi risiko salah ketik key."),
    ("Pola MVVM", "Pemisahan model, view, dan viewmodel membuat kode lebih terstruktur: tampilan tidak bercampur dengan logika pemanggilan API, sehingga lebih mudah dibaca, diuji, dan dikembangkan."),
]:
    titled(title, desc, bullet=True)

save(base_dir, 10)
