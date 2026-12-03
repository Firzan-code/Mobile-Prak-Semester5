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
    hrun = hp.add_run("Laporan Praktikum Pemrograman Mobile — Modul VII")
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
p_top.add_run("LAPORAN PRAKTIKUM\nPEMROGRAMAN MOBILE")
set_para_font(p_top, font_size=16, bold=True, space_after=12, align=WD_ALIGN_PARAGRAPH.CENTER)

p_modul = doc.add_paragraph()
p_modul.add_run("MODUL VII\nNAVIGASI ANTAR HALAMAN MENGGUNAKAN MATERIALPAGEROUTE\nDAN NAMED ROUTE")
set_para_font(p_modul, font_size=13, bold=True, space_after=18, align=WD_ALIGN_PARAGRAPH.CENTER)

p_tugas = doc.add_paragraph()
p_tugas.add_run("TUGAS:\nIMPLEMENTASI NAVIGASI DUA HALAMAN (HOME & TUJUAN)\nMENGGUNAKAN NAMED ROUTE PADA FLUTTER")
set_para_font(p_tugas, font_size=12, bold=True, space_after=24, align=WD_ALIGN_PARAGRAPH.CENTER)

logo_path = r"C:\Users\Zann\OneDrive\Dokumen\Semester 5\Mobile Prak\uin_logo.png"
if os.path.exists(logo_path):
    p_logo = doc.add_paragraph()
    p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo.paragraph_format.space_before = Pt(6)
    p_logo.paragraph_format.space_after = Pt(24)
    p_logo.add_run().add_picture(logo_path, width=Inches(2.1))

p_disusun = doc.add_paragraph()
p_disusun.add_run("Disusun Oleh:\n")
set_para_font(p_disusun, font_size=12, bold=False, space_after=6, align=WD_ALIGN_PARAGRAPH.CENTER)

p_identitas = doc.add_paragraph()
r1 = p_identitas.add_run("SAFRI FIRZAN SURURI\n")
r1.bold = True
r2 = p_identitas.add_run("NIM. 240605110084\nKelas: Praktikum Mobile A")
set_para_font(p_identitas, font_size=12, bold=False, space_after=40, align=WD_ALIGN_PARAGRAPH.CENTER)

p_instansi = doc.add_paragraph()
p_instansi.add_run(
    "PROGRAM STUDI TEKNIK INFORMATIKA\n"
    "FAKULTAS SAINS DAN TEKNOLOGI\n"
    "UNIVERSITAS ISLAM NEGERI MAULANA MALIK IBRAHIM MALANG\n"
    "2026"
)
set_para_font(p_instansi, font_size=13, bold=True, space_after=0, align=WD_ALIGN_PARAGRAPH.CENTER)

doc.add_page_break()

# ==================== 7.1 TUJUAN ====================
p_h1 = doc.add_paragraph()
p_h1.add_run("7.1. TUJUAN PRAKTIKUM")
set_para_font(p_h1, font_size=13, bold=True, space_after=6)

tujuan_list = [
    "1. Memahami konsep dasar sistem navigasi dan perutean (routing) antar halaman pada framework Flutter menggunakan konsep tumpukan (stack navigation).",
    "2. Mengimplementasikan mekanisme navigasi langsung tanpa rute terdaftar menggunakan Navigator.push(MaterialPageRoute(...)) dan Navigator.pop(context).",
    "3. Mengimplementasikan mekanisme navigasi terstruktur berbasis rute bernama menggunakan Navigator.pushNamed() dan Navigator.pop() dengan registrasi rute pada MaterialApp.",
    "4. Mampu merancang arsitektur aplikasi multi-halaman yang modular dengan memisahkan kode program ke dalam beberapa berkas terpisah (main.dart, home.dart, dan tujuan.dart).",
    "5. Mendemonstrasikan aplikasi Flutter dengan antarmuka yang responsif, interaktif, dan konsisten saat berpindah maupun kembali antar halaman."
]

for t in tujuan_list:
    p_t = doc.add_paragraph()
    p_t.add_run(t)
    set_para_font(p_t, font_size=12, space_after=4, align=WD_ALIGN_PARAGRAPH.JUSTIFY)

# ==================== 7.2 LANGKAH KERJA ====================
p_h2 = doc.add_paragraph()
p_h2.paragraph_format.space_before = Pt(12)
p_h2.add_run("7.2. LANGKAH KERJA SINGKAT")
set_para_font(p_h2, font_size=13, bold=True, space_after=6)

langkah_steps = [
    ("1. Penyiapan Proyek Flutter demo_navigasi",
     "Membuat proyek Flutter baru bernama demo_navigasi dan menyusun struktur berkas lib/ yang modular menjadi tiga berkas utama, yaitu main.dart, home.dart, dan tujuan.dart."),
    ("2. Eksplorasi Navigasi MaterialPageRoute (Percobaan 1)",
     "Menerapkan navigasi langsung pada percobaan1_material_page_route.dart menggunakan Navigator.push(context, MaterialPageRoute(builder: (context) => const Tujuan())) serta Navigator.pop(context) untuk kembali."),
    ("3. Eksplorasi Navigasi Named Route (Percobaan 2)",
     "Menerapkan pendaftaran tabel rute pada MaterialApp di percobaan2_named_route.dart dengan initialRoute: '/' dan routes: {'/': ..., '/tujuan': ...} serta pemanggilan Navigator.pushNamed(context, '/tujuan')."),
    ("4. Implementasi Tugas: Aplikasi Dua Halaman Terpisah dengan Named Route",
     "Pada lib/main.dart, dikonfigurasi initialRoute dan mapping rute ke HomePage dan TujuanPage. Halaman utama (lib/home.dart) menampilkan kartu modern dengan ikon rumah dan tombol navigasi biru 'Ke Halaman Tujuan'."),
    ("5. Implementasi Halaman Tujuan dan Mekanisme Kembali",
     "Pada lib/tujuan.dart, dirancang antarmuka dengan AppBar toska dan kartu terpusat yang memuat tombol 'Kembali ke Home' yang memanggil Navigator.pop(context)."),
    ("6. Pengujian Unit/Widget & Verifikasi Perutean",
     "Membuat test script pada test/widget_test.dart untuk memvalidasi perpindahan halaman dan tombol kembali secara otomatis.")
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

# ==================== 7.3 KODE PROGRAM ====================
p_h3 = doc.add_paragraph()
p_h3.paragraph_format.space_before = Pt(12)
p_h3.paragraph_format.keep_with_next = True
p_h3.add_run("7.3. KODE PROGRAM")
set_para_font(p_h3, font_size=13, bold=True, space_after=6, align=WD_ALIGN_PARAGRAPH.LEFT)

para("Berikut adalah implementasi kode sumber lengkap untuk tugas navigasi Named Route dua halaman pada proyek demo_navigasi yang dipisahkan menjadi tiga berkas (main.dart, home.dart, dan tujuan.dart):")

sub("a. Registrasi Rute pada MaterialApp (lib/main.dart)")
code_block("""
import 'package:flutter/material.dart';
import 'home.dart';
import 'tujuan.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Tugas Modul 7 - Named Route',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.blueAccent),
        useMaterial3: true,
      ),
      initialRoute: '/',
      routes: {
        '/': (context) => const HomePage(),
        '/tujuan': (context) => const TujuanPage(),
      },
    );
  }
}
""")

sub("b. Halaman Utama (lib/home.dart)")
code_block("""
import 'package:flutter/material.dart';

class HomePage extends StatelessWidget {
  const HomePage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color(0xFFF5F7FA),
      appBar: AppBar(
        title: const Text(
          "Halaman Utama",
          style: TextStyle(fontWeight: FontWeight.bold),
        ),
        backgroundColor: Colors.blueAccent,
        foregroundColor: Colors.white,
        centerTitle: true,
        elevation: 2,
      ),
      body: SafeArea(
        child: Center(
          child: ConstrainedBox(
            constraints: const BoxConstraints(maxWidth: 380),
            child: Padding(
              padding: const EdgeInsets.all(20.0),
              child: Card(
                elevation: 4,
                shape: RoundedRectangleBorder(
                  borderRadius: BorderRadius.circular(16),
                ),
                child: Padding(
                  padding: const EdgeInsets.symmetric(horizontal: 20.0, vertical: 28.0),
                  child: Column(
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      const Icon(Icons.home_rounded, size: 64, color: Colors.blueAccent),
                      const SizedBox(height: 16),
                      const Text(
                        "Aplikasi Navigasi Flutter",
                        style: TextStyle(
                          fontSize: 20,
                          fontWeight: FontWeight.bold,
                          color: Color(0xFF1E293B),
                        ),
                        textAlign: TextAlign.center,
                      ),
                      const SizedBox(height: 12),
                      const Text(
                        "Ini adalah Halaman Utama aplikasi.\\nTekan tombol di bawah untuk menuju ke Halaman Tujuan dengan Named Route.",
                        style: TextStyle(fontSize: 13, height: 1.4, color: Color(0xFF64748B)),
                        textAlign: TextAlign.center,
                      ),
                      const SizedBox(height: 24),
                      SizedBox(
                        width: double.infinity,
                        child: ElevatedButton.icon(
                          style: ElevatedButton.styleFrom(
                            backgroundColor: Colors.blueAccent,
                            foregroundColor: Colors.white,
                            padding: const EdgeInsets.symmetric(vertical: 14),
                            shape: RoundedRectangleBorder(
                              borderRadius: BorderRadius.circular(12),
                            ),
                            elevation: 2,
                          ),
                          onPressed: () {
                            Navigator.pushNamed(context, '/tujuan');
                          },
                          icon: const Icon(Icons.arrow_forward_rounded),
                          label: const Text(
                            "Ke Halaman Tujuan",
                            style: TextStyle(fontSize: 15, fontWeight: FontWeight.bold),
                          ),
                        ),
                      ),
                    ],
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
""")

sub("c. Halaman Tujuan (lib/tujuan.dart)")
code_block("""
import 'package:flutter/material.dart';

class TujuanPage extends StatelessWidget {
  const TujuanPage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color(0xFFF5F7FA),
      appBar: AppBar(
        title: const Text(
          "Halaman Tujuan",
          style: TextStyle(fontWeight: FontWeight.bold),
        ),
        backgroundColor: Colors.teal,
        foregroundColor: Colors.white,
        centerTitle: true,
        elevation: 2,
      ),
      body: SafeArea(
        child: Center(
          child: ConstrainedBox(
            constraints: const BoxConstraints(maxWidth: 380),
            child: Padding(
              padding: const EdgeInsets.all(20.0),
              child: Card(
                elevation: 4,
                shape: RoundedRectangleBorder(
                  borderRadius: BorderRadius.circular(16),
                ),
                child: Padding(
                  padding: const EdgeInsets.symmetric(horizontal: 20.0, vertical: 28.0),
                  child: Column(
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      const Icon(Icons.flag_circle_rounded, size: 64, color: Colors.teal),
                      const SizedBox(height: 16),
                      const Text(
                        "Halaman Tujuan",
                        style: TextStyle(
                          fontSize: 20,
                          fontWeight: FontWeight.bold,
                          color: Color(0xFF1E293B),
                        ),
                        textAlign: TextAlign.center,
                      ),
                      const SizedBox(height: 12),
                      const Text(
                        "Selamat datang di Halaman Tujuan!\\nNavigasi berhasil menggunakan Named Route. Tekan tombol di bawah untuk kembali.",
                        style: TextStyle(fontSize: 13, height: 1.4, color: Color(0xFF64748B)),
                        textAlign: TextAlign.center,
                      ),
                      const SizedBox(height: 24),
                      SizedBox(
                        width: double.infinity,
                        child: ElevatedButton.icon(
                          style: ElevatedButton.styleFrom(
                            backgroundColor: Colors.teal,
                            foregroundColor: Colors.white,
                            padding: const EdgeInsets.symmetric(vertical: 14),
                            shape: RoundedRectangleBorder(
                              borderRadius: BorderRadius.circular(12),
                            ),
                            elevation: 2,
                          ),
                          onPressed: () {
                            Navigator.pop(context);
                          },
                          icon: const Icon(Icons.arrow_back_rounded),
                          label: const Text(
                            "Kembali ke Home",
                            style: TextStyle(fontSize: 15, fontWeight: FontWeight.bold),
                          ),
                        ),
                      ),
                    ],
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
""")

# ==================== 7.4 SCREENSHOT ====================
p_h4 = doc.add_paragraph()
p_h4.paragraph_format.space_before = Pt(12)
p_h4.paragraph_format.keep_with_next = True
p_h4.add_run("7.4. HASIL DAN SCREENSHOT APLIKASI")
set_para_font(p_h4, font_size=13, bold=True, space_after=6, align=WD_ALIGN_PARAGRAPH.LEFT)

p_scr_desc = doc.add_paragraph()
p_scr_desc.add_run("Aplikasi navigasi antar halaman berbasis Named Route telah berhasil dijalankan dan diuji. Antarmuka kedua halaman tertata simetris, rapi, dan responsif. Berikut adalah bukti screenshot tampilan antarmuka aplikasi:")
set_para_font(p_scr_desc, font_size=12, space_after=8, align=WD_ALIGN_PARAGRAPH.JUSTIFY)

base_dir = r"C:\Users\Zann\OneDrive\Dokumen\Semester 5\Mobile Prak\Modul7"
img_home = os.path.join(base_dir, "screenshot_tugas_home.png")
img_tujuan = os.path.join(base_dir, "screenshot_tugas_tujuan.png")

if os.path.exists(img_home):
    p_img1 = doc.add_paragraph()
    p_img1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img1.paragraph_format.space_after = Pt(4)
    p_img1.paragraph_format.keep_with_next = True
    p_img1.add_run().add_picture(img_home, width=Inches(2.5))

    p_cap1 = doc.add_paragraph()
    r_cap1 = p_cap1.add_run("Gambar 7.1. Tampilan Halaman Utama (Home) dengan Tombol Navigasi Named Route")
    r_cap1.italic = True
    set_para_font(p_cap1, font_size=10, italic=True, space_after=14, align=WD_ALIGN_PARAGRAPH.CENTER)

if os.path.exists(img_tujuan):
    p_img2 = doc.add_paragraph()
    p_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img2.paragraph_format.space_after = Pt(4)
    p_img2.paragraph_format.keep_with_next = True
    p_img2.add_run().add_picture(img_tujuan, width=Inches(2.5))

    p_cap2 = doc.add_paragraph()
    r_cap2 = p_cap2.add_run("Gambar 7.2. Tampilan Halaman Tujuan dengan Tombol Kembali (Navigator.pop)")
    r_cap2.italic = True
    set_para_font(p_cap2, font_size=10, italic=True, space_after=16, align=WD_ALIGN_PARAGRAPH.CENTER)

# ==================== 7.5 KESIMPULAN ====================
p_h5 = doc.add_paragraph()
p_h5.paragraph_format.space_before = Pt(12)
p_h5.paragraph_format.keep_with_next = True
p_h5.add_run("7.5. KESIMPULAN")
set_para_font(p_h5, font_size=13, bold=True, space_after=6, align=WD_ALIGN_PARAGRAPH.LEFT)

kesimpulan_points = [
    ("Konsep Stack Navigation pada Flutter",
     "Navigasi dalam Flutter dikelola secara efisien dengan paradigma Last-In First-Out (LIFO). Fungsi Navigator.push menambahkan rute baru ke atas tumpukan layar, sementara Navigator.pop menghapus rute teratas untuk kembali ke layar sebelumnya."),
    ("Kelebihan Named Route untuk Skalabilitas Proyek",
     "Penggunaan Named Route memisahkan definisi rute dari logika pemanggilan tombol. Seluruh rute terpusat pada properti routes: di MaterialApp, memudahkan konfigurasi deep-linking, refactoring nama rute, serta pemeliharaan proyek berskala menengah hingga besar."),
    ("Kelebihan MaterialPageRoute untuk Aplikasi Ringan",
     "MaterialPageRoute sangat praktis dan cepat untuk navigasi ad-hoc atau proyek sederhana yang hanya terdiri dari dua atau tiga layar tanpa memerlukan pendaftaran nama rute di tingkat root aplikasi."),
    ("Modularitas Struktur Berkas",
     "Pemisahan halaman ke dalam file main.dart, home.dart, dan tujuan.dart meningkatkan keterbacaan kode (readability), mencegah berkas utama menjadi terlalu padat, dan mendukung prinsip modularitas pada rekayasa perangkat lunak mobile.")
]

for title, desc in kesimpulan_points:
    p_k = doc.add_paragraph()
    p_k.paragraph_format.left_indent = Inches(0.22)
    p_k.paragraph_format.first_line_indent = Inches(-0.15)
    r_k = p_k.add_run("• " + title + ": ")
    r_k.bold = True
    p_k.add_run(desc)
    set_para_font(p_k, font_size=12, space_after=6, align=WD_ALIGN_PARAGRAPH.JUSTIFY)

out_docx = os.path.join(base_dir, "240605110084_Safri Firzan Sururi_Mobile Prak_Modul 7.docx")
doc.save(out_docx)
print("Successfully generated DOCX:", out_docx)

out_docx_alt = os.path.join(base_dir, "Laporan_Modul_07.docx")
doc.save(out_docx_alt)
print("Successfully generated copy DOCX:", out_docx_alt)
