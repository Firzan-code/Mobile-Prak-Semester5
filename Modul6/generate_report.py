import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

doc = docx.Document()

# Margins: 3 cm top, bottom, right; 4 cm left
for section in doc.sections:
    section.top_margin = Inches(1.18)    # 3 cm
    section.bottom_margin = Inches(1.18) # 3 cm
    section.left_margin = Inches(1.57)   # 4 cm
    section.right_margin = Inches(1.18)  # 3 cm
    section.different_first_page_header_footer = True
    hdr = section.header
    hp = hdr.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hrun = hp.add_run('Laporan Praktikum Pemrograman Mobile — Modul VI')
    hrun.font.name = 'Times New Roman'; hrun.font.size = Pt(9); hrun.italic = True
    hrun.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
    pBdr = OxmlElement('w:pBdr')
    bot = OxmlElement('w:bottom')
    bot.set(qn('w:val'), 'single'); bot.set(qn('w:sz'), '4'); bot.set(qn('w:space'), '3'); bot.set(qn('w:color'), 'CCCCCC')
    pBdr.append(bot); hp._p.get_or_add_pPr().append(pBdr)
    ftr = section.footer
    fp = ftr.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    fr1 = fp.add_run('Halaman '); fr1.font.name = 'Times New Roman'; fr1.font.size = Pt(9); fr1.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
    fld = OxmlElement('w:fldSimple'); fld.set(qn('w:instr'), 'PAGE'); fp._p.append(fld)

def set_para_font(p, font_name='Times New Roman', font_size=12, bold=False, italic=False, color=None, space_after=6, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.LEFT):
    p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = line_spacing
    for run in p.runs:
        run.font.name = font_name
        run.font.size = Pt(font_size)
        if bold: run.bold = True
        if italic: run.italic = True
        if color: run.font.color.rgb = color

def sub(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.keep_with_next = True
    p.add_run(text)
    set_para_font(p, font_size=12, bold=True, space_after=4, align=WD_ALIGN_PARAGRAPH.LEFT)

def para(text):
    p = doc.add_paragraph()
    p.add_run(text)
    set_para_font(p, font_size=12, space_after=6, align=WD_ALIGN_PARAGRAPH.JUSTIFY)

def code_block(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pPr = p._p.get_or_add_pPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), 'F4F4F4')
    pPr.append(shd)
    p.paragraph_format.left_indent = Inches(0.10)
    p.paragraph_format.right_indent = Inches(0.10)
    p.paragraph_format.space_before = Pt(2)
    r = p.add_run(text.strip('\n'))
    r.font.name = 'Consolas'
    r.font.size = Pt(8)
    r._element.rPr.rFonts.set(qn('w:eastAsia'), 'Consolas')
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.line_spacing = 1.05

# ==================== COVER ====================
p_top = doc.add_paragraph()
p_top.add_run('LAPORAN PRAKTIKUM\nPEMROGRAMAN MOBILE')
set_para_font(p_top, font_size=16, bold=True, space_after=12, align=WD_ALIGN_PARAGRAPH.CENTER)

p_modul = doc.add_paragraph()
p_modul.add_run('MODUL VI\nWIDGET GRIDVIEW, LISTVIEW, GRIDVIEW.BUILDER,\nDAN LISTVIEW.BUILDER')
set_para_font(p_modul, font_size=14, bold=True, space_after=18, align=WD_ALIGN_PARAGRAPH.CENTER)

p_tugas = doc.add_paragraph()
p_tugas.add_run('TUGAS:\nIMPLEMENTASI UI DAFTAR GAME MENGGUNAKAN LISTVIEW.BUILDER & FREETOGAME REST API')
set_para_font(p_tugas, font_size=12, bold=True, space_after=24, align=WD_ALIGN_PARAGRAPH.CENTER)

logo_path = r'C:\Users\Zann\OneDrive\Dokumen\Semester 5\Mobile Prak\uin_logo.png'
if os.path.exists(logo_path):
    p_logo = doc.add_paragraph()
    p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo.paragraph_format.space_before = Pt(6)
    p_logo.paragraph_format.space_after = Pt(24)
    p_logo.add_run().add_picture(logo_path, width=Inches(2.1))

p_disusun = doc.add_paragraph()
p_disusun.add_run('Disusun Oleh:\n')
set_para_font(p_disusun, font_size=12, bold=False, space_after=6, align=WD_ALIGN_PARAGRAPH.CENTER)

p_identitas = doc.add_paragraph()
r1 = p_identitas.add_run('SAFRI FIRZAN SURURI\n')
r1.bold = True
r2 = p_identitas.add_run('NIM. 240605110084\nKelas: Praktikum Mobile A')
set_para_font(p_identitas, font_size=12, bold=False, space_after=40, align=WD_ALIGN_PARAGRAPH.CENTER)

p_instansi = doc.add_paragraph()
p_instansi.add_run(
    'PROGRAM STUDI TEKNIK INFORMATIKA\n'
    'FAKULTAS SAINS DAN TEKNOLOGI\n'
    'UNIVERSITAS ISLAM NEGERI MAULANA MALIK IBRAHIM MALANG\n'
    '2026'
)
set_para_font(p_instansi, font_size=13, bold=True, space_after=0, align=WD_ALIGN_PARAGRAPH.CENTER)

doc.add_page_break()

# ==================== 6.1 TUJUAN ====================
p_h1 = doc.add_paragraph()
p_h1.add_run('6.1. TUJUAN PRAKTIKUM')
set_para_font(p_h1, font_size=13, bold=True, space_after=6)

tujuan_list = [
    '1. Memahami konsep dan mekanisme pengambilan data secara asinkron dari REST API publik (FreeToGame API) menggunakan HTTP request pada Flutter.',
    '2. Mampu menerapkan widget ListView.builder untuk menampilkan data game dinamis secara efisien dengan teknik lazy loading.',
    '3. Mampu merancang antarmuka pengguna (UI) yang rapi, responsif, dan konsisten dengan modular widget menggunakan fungsi _listItem yang mengombinasikan Container, Row, Column, dan ClipRRect.',
    '4. Memahami penanganan status loading (CircularProgressIndicator), penanganan galat jaringan (error state), serta penanganan CORS pada Flutter Web.'
]

for t in tujuan_list:
    p_t = doc.add_paragraph()
    p_t.add_run(t)
    set_para_font(p_t, font_size=12, space_after=4, align=WD_ALIGN_PARAGRAPH.JUSTIFY)

# ==================== 6.2 LANGKAH KERJA ====================
p_h2 = doc.add_paragraph()
p_h2.paragraph_format.space_before = Pt(12)
p_h2.add_run('6.2. LANGKAH KERJA SINGKAT')
set_para_font(p_h2, font_size=13, bold=True, space_after=6)

langkah_steps = [
    ('1. Penyiapan Proyek & Konfigurasi Dependensi',
     'Membuat proyek Flutter demo_listview_builder, kemudian menambahkan dependensi paket "http: ^1.6.0" pada bagian dependencies file pubspec.yaml dan menjalankan perintah "flutter pub get".'),
    ('2. Implementasi Fungsi Request API (_ambilData)',
     'Membuat method asinkron _ambilData() di dalam _MyHomePageState yang melakukan HTTP GET request ke https://www.freetogame.com/api/games. Hasil response berstatus 200 di-decode menggunakan jsonDecode(), lalu diambil 20 item pertama (data.take(20).toList()) dan disimpan ke list dataGame melalui setState().'),
    ('3. Pembuatan Widget Aksi (_tombolBaca)',
     'Mendefinisikan fungsi _tombolBaca() yang mengembalikan widget Container berlatar oranye (Colors.orange), sudut membulat (BorderRadius.circular(15)), padding simetris, dan teks putih "Baca Info".'),
    ('4. Perancangan Tata Letak Item (_listItem)',
     'Mendefinisikan fungsi _listItem(url, judul, genre, rilis) menggunakan Container berlatar putih dengan shadow halus, Row berisi thumbnail gambar (ClipRRect + Image.network), SizedBox, serta Expanded Column untuk judul, genre, tanggal rilis, dan _tombolBaca().'),
    ('5. Integrasi ListView.builder pada Scaffold Body',
     'Mengonfigurasi body Scaffold dengan ListView.builder sepanjang dataGame.length yang memetakan setiap indeks ke pemanggilan _listItem().'),
    ('6. Pengujian Aplikasi dan Penanganan Gambar (CORS)',
     'Menguji aplikasi pada perangkat target dan menangani pembatasan CORS gambar pada Flutter Web melalui conditional proxy wsrv.nl khusus saat kIsWeb.')
]

for title, desc in langkah_steps:
    p_st = doc.add_paragraph()
    p_st.paragraph_format.space_before = Pt(6)
    p_st.paragraph_format.keep_with_next = True
    p_st.add_run(title)
    set_para_font(p_st, font_size=12, bold=True, space_after=2, align=WD_ALIGN_PARAGRAPH.LEFT)

    p_s = doc.add_paragraph()
    p_s.paragraph_format.left_indent = Inches(0.22)
    p_s.add_run(desc)
    set_para_font(p_s, font_size=12, space_after=6, align=WD_ALIGN_PARAGRAPH.JUSTIFY)

# ==================== 6.3 KODE PROGRAM ====================
p_h3 = doc.add_paragraph()
p_h3.paragraph_format.space_before = Pt(12)
p_h3.paragraph_format.keep_with_next = True
p_h3.add_run('6.3. KODE PROGRAM (lib/main.dart)')
set_para_font(p_h3, font_size=13, bold=True, space_after=6, align=WD_ALIGN_PARAGRAPH.LEFT)

para('Berikut adalah kode sumber lengkap aplikasi daftar game berbasis ListView.builder dan FreeToGame API pada proyek demo_listview_builder:')

sub('a. Dependensi (pubspec.yaml)')
code_block("""
dependencies:
  flutter:
    sdk: flutter
  http: ^1.6.0
""")

sub('b. Entry Point, State, dan Request API (_ambilData) — lib/main.dart')
code_block("""
import 'dart:convert';
import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Daftar Game - FreeToGame API',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.amber),
        useMaterial3: true,
      ),
      home: const MyHomePage(title: 'Daftar Game - FreeToGame API'),
    );
  }
}

class MyHomePage extends StatefulWidget {
  const MyHomePage({super.key, required this.title});
  final String title;

  @override
  State<MyHomePage> createState() => _MyHomePageState();
}

class _MyHomePageState extends State<MyHomePage> {
  List dataGame = [];
  bool isLoading = true;
  String errorMessage = '';

  @override
  void initState() {
    super.initState();
    _ambilData();
  }

  Future _ambilData() async {
    try {
      final response = await http.get(
        Uri.parse('https://www.freetogame.com/api/games'),
      );

      if (response.statusCode == 200) {
        final data = jsonDecode(response.body);
        setState(() {
          dataGame = data.take(20).toList();
          isLoading = false;
        });
      } else {
        setState(() {
          isLoading = false;
          errorMessage = 'Gagal load data dari FreeToGame API';
        });
        throw Exception('Gagal load data dari FreeToGame API');
      }
    } catch (e) {
      debugPrint('Error: $e');
      setState(() {
        isLoading = false;
        errorMessage = 'Terjadi kesalahan: $e';
      });
    }
  }
""")

sub('c. Tampilan Scaffold & ListView.builder — lib/main.dart')
code_block("""
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color(0xFFF5F5F5),
      appBar: AppBar(
        backgroundColor: Colors.amber,
        title: Text(
          widget.title,
          style: const TextStyle(fontWeight: FontWeight.bold),
        ),
        actions: [
          IconButton(
            icon: const Icon(Icons.refresh),
            onPressed: () {
              setState(() {
                isLoading = true;
                errorMessage = '';
              });
              _ambilData();
            },
            tooltip: 'Segarkan Data',
          ),
        ],
      ),
      body: isLoading
          ? const Center(
              child: Column(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  CircularProgressIndicator(color: Colors.amber),
                  SizedBox(height: 12),
                  Text('Memuat data dari FreeToGame API...'),
                ],
              ),
            )
          : errorMessage.isNotEmpty && dataGame.isEmpty
              ? Center(
                  child: Column(
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: [
                      const Icon(Icons.error_outline, size: 48, color: Colors.red),
                      const SizedBox(height: 10),
                      Text(errorMessage),
                      const SizedBox(height: 10),
                      ElevatedButton(
                        onPressed: () {
                          setState(() {
                            isLoading = true;
                            errorMessage = '';
                          });
                          _ambilData();
                        },
                        child: const Text('Coba Lagi'),
                      ),
                    ],
                  ),
                )
              : ListView.builder(
                  padding: const EdgeInsets.all(10),
                  itemCount: dataGame.length,
                  itemBuilder: (context, index) {
                    return _listItem(
                      dataGame[index]['thumbnail'] ?? 'https://via.placeholder.com/150',
                      dataGame[index]['title'] ?? 'Tidak ada judul',
                      dataGame[index]['genre'] ?? 'Tidak ada genre',
                      dataGame[index]['release_date'] ?? 'Tidak ada tanggal',
                    );
                  },
                ),
    );
  }
}
""")

sub('d. Modular Widget (_tombolBaca & _listItem) — lib/main.dart')
code_block("""
Container _tombolBaca() {
  return Container(
    padding: const EdgeInsets.symmetric(vertical: 5, horizontal: 15),
    decoration: BoxDecoration(
      color: Colors.orange,
      borderRadius: BorderRadius.circular(15),
    ),
    child: const Text(
      'Baca Info',
      style: TextStyle(color: Colors.white, fontSize: 13),
    ),
  );
}

Container _listItem(String url, String judul, String genre, String rilis) {
  final finalUrl = kIsWeb ? 'https://wsrv.nl/?url=${Uri.encodeComponent(url)}' : url;

  return Container(
    padding: const EdgeInsets.all(15),
    margin: const EdgeInsets.only(bottom: 10),
    decoration: BoxDecoration(
      color: Colors.white,
      borderRadius: BorderRadius.circular(15),
      boxShadow: [
        BoxShadow(
          color: Colors.black.withValues(alpha: 0.06),
          blurRadius: 6,
          offset: const Offset(0, 2),
        ),
      ],
    ),
    child: Row(
      children: [
        ClipRRect(
          borderRadius: BorderRadius.circular(5),
          child: Image.network(
            finalUrl,
            width: 70,
            height: 70,
            fit: BoxFit.cover,
            errorBuilder: (context, error, stackTrace) {
              return Container(
                width: 70,
                height: 70,
                color: Colors.grey.shade300,
                child: const Icon(Icons.image_not_supported, color: Colors.grey),
              );
            },
          ),
        ),
        const SizedBox(width: 10),
        Expanded(
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                judul,
                style: const TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
              ),
              const SizedBox(height: 5),
              Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(genre, style: const TextStyle(color: Colors.grey)),
                      const SizedBox(height: 2),
                      Text(rilis, style: const TextStyle(color: Colors.grey)),
                    ],
                  ),
                  _tombolBaca(),
                ],
              ),
            ],
          ),
        ),
      ],
    ),
  );
}
""")

# ==================== 6.4 SCREENSHOT ====================
p_h4 = doc.add_paragraph()
p_h4.paragraph_format.space_before = Pt(12)
p_h4.paragraph_format.keep_with_next = True
p_h4.add_run('6.4. HASIL DAN SCREENSHOT APLIKASI')
set_para_font(p_h4, font_size=13, bold=True, space_after=6, align=WD_ALIGN_PARAGRAPH.LEFT)

p_scr_desc = doc.add_paragraph()
p_scr_desc.add_run('Aplikasi telah berhasil dijalankan dan menampilkan 20 daftar game dari FreeToGame API dengan tata letak ListView.builder yang rapi. Berikut adalah bukti screenshot tampilan antarmuka aplikasi:')
set_para_font(p_scr_desc, font_size=12, space_after=8, align=WD_ALIGN_PARAGRAPH.JUSTIFY)

img_path = r'C:\Users\Zann\OneDrive\Dokumen\Semester 5\Mobile Prak\Modul6\screenshot_mobile.png'
if os.path.exists(img_path):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_after = Pt(4)
    p_img.paragraph_format.keep_with_next = True
    p_img.add_run().add_picture(img_path, width=Inches(2.8))

    p_cap = doc.add_paragraph()
    r_cap = p_cap.add_run('Gambar 6.1. Tampilan Hasil Implementasi ListView.builder Daftar Game dari FreeToGame API')
    r_cap.italic = True
    set_para_font(p_cap, font_size=10, italic=True, space_after=14, align=WD_ALIGN_PARAGRAPH.CENTER)

# ==================== 6.5 KESIMPULAN ====================
p_h5 = doc.add_paragraph()
p_h5.paragraph_format.space_before = Pt(12)
p_h5.paragraph_format.keep_with_next = True
p_h5.add_run('6.5. KESIMPULAN')
set_para_font(p_h5, font_size=13, bold=True, space_after=6, align=WD_ALIGN_PARAGRAPH.LEFT)

kesimpulan_points = [
    ('Pemanfaatan REST API Publik pada Flutter',
     'Pengambilan data dari FreeToGame API berhasil dilakukan dengan memanfaatkan paket http dan library dart:convert. Mekanisme asynchronous (async/await dan Future) memungkinkan proses pengambilan data jaringan berjalan di background tanpa memblokir antarmuka, dengan pembaruan state melalui setState().'),
    ('Efisiensi ListView.builder untuk Data Dinamis',
     'Widget ListView.builder terbukti efisien untuk merender dataset game dinamis karena mengadopsi mekanisme lazy loading (hanya me-render item yang tampak pada layar).'),
    ('Modularitas dan Fleksibilitas Layout UI',
     'Pemisahan widget menjadi fungsi helper (_listItem dan _tombolBaca) mempermudah pemeliharaan kode serta menjaga konsistensi tampilan melalui kombinasi Container, Row, Column, dan ClipRRect.'),
    ('Karakteristik Lintas Platform Flutter',
     'Praktikum ini melatih pemahaman perbedaan perilaku jaringan pada platform target, termasuk penanganan kebijakan CORS untuk gambar pada Flutter Web melalui proxy kondisional saat kIsWeb.')
]

for title, desc in kesimpulan_points:
    p_k = doc.add_paragraph()
    p_k.paragraph_format.left_indent = Inches(0.22)
    p_k.paragraph_format.first_line_indent = Inches(-0.15)
    r_k = p_k.add_run('• ' + title + ': ')
    r_k.bold = True
    p_k.add_run(desc)
    set_para_font(p_k, font_size=12, space_after=6, align=WD_ALIGN_PARAGRAPH.JUSTIFY)

base_dir = r'C:\Users\Zann\OneDrive\Dokumen\Semester 5\Mobile Prak\Modul6'
out_docx = os.path.join(base_dir, '240605110084_Safri Firzan Sururi_Mobile Prak_Modul 6.docx')
doc.save(out_docx)
print('Successfully generated DOCX:', out_docx)

out_docx_alt = os.path.join(base_dir, 'Laporan_Modul_06.docx')
doc.save(out_docx_alt)
print('Successfully generated copy DOCX:', out_docx_alt)
