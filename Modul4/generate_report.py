import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os
import shutil
import win32com.client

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
    hrun = hp.add_run("Laporan Praktikum Pemrograman Mobile — Modul IV")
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

def image(path, caption, width=2.4):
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

base_dir = r"C:\Users\Zann\OneDrive\Dokumen\Semester 5\Mobile Prak\Modul4"
logo_path = r"C:\Users\Zann\OneDrive\Dokumen\Semester 5\Mobile Prak\uin_logo.png"

# ==================== COVER ====================
p = doc.add_paragraph(); p.add_run("LAPORAN PRAKTIKUM\nPEMROGRAMAN MOBILE")
set_para_font(p, font_size=16, bold=True, space_after=12, align=WD_ALIGN_PARAGRAPH.CENTER)

p = doc.add_paragraph(); p.add_run("MODUL IV\nWIDGET FLEXIBLE DAN EXPANDED")
set_para_font(p, font_size=13, bold=True, space_after=18, align=WD_ALIGN_PARAGRAPH.CENTER)

p = doc.add_paragraph(); p.add_run("TUGAS:\nCONTROL BAR PEMUTAR MUSIK DENGAN EXPANDED DAN FLEXIBLE\n(demo_flexible)")
set_para_font(p, font_size=12, bold=True, space_after=20, align=WD_ALIGN_PARAGRAPH.CENTER)

if os.path.exists(logo_path):
    p_logo = doc.add_paragraph(); p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo.paragraph_format.space_before = Pt(6); p_logo.paragraph_format.space_after = Pt(20)
    p_logo.add_run().add_picture(logo_path, width=Inches(2.1))

p = doc.add_paragraph(); p.add_run("Disusun Oleh:\n")
set_para_font(p, font_size=12, space_after=6, align=WD_ALIGN_PARAGRAPH.CENTER)

p = doc.add_paragraph(); r1 = p.add_run("SAFRI FIRZAN SURURI\n"); r1.bold = True
p.add_run("NIM. 240605110084\nKelas: Praktikum Mobile A\nTanggal Pengumpulan: 27 November 2026")
set_para_font(p, font_size=12, space_after=36, align=WD_ALIGN_PARAGRAPH.CENTER)

p = doc.add_paragraph()
p.add_run("PROGRAM STUDI TEKNIK INFORMATIKA\nFAKULTAS SAINS DAN TEKNOLOGI\nUNIVERSITAS ISLAM NEGERI MAULANA MALIK IBRAHIM MALANG\n2026")
set_para_font(p, font_size=13, bold=True, space_after=0, align=WD_ALIGN_PARAGRAPH.CENTER)
doc.add_page_break()

# ==================== 4.1 TUJUAN ====================
heading("4.1. TUJUAN PRAKTIKUM")
for t in [
    "1. Memahami konsep dan fungsi widget Row, Flexible, dan Expanded dalam menyusun tata letak (layout) responsif di Flutter.",
    "2. Membedakan efek pengaturan properti flex dan fit (FlexFit.loose vs FlexFit.tight) pada widget Flexible.",
    "3. Memahami perbedaan perilaku widget Flexible dan Expanded dalam mendistribusikan ruang kosong secara proporsional.",
    "4. Mampu merancang antarmuka Control Bar pemutar musik di bagian bawah layar dengan proporsi tombol yang seimbang dan tombol Play yang menonjol.",
]:
    p = doc.add_paragraph(); p.add_run(t)
    set_para_font(p, font_size=12, space_after=4, align=WD_ALIGN_PARAGRAPH.JUSTIFY)

# ==================== 4.2 LANGKAH KERJA ====================
heading("4.2. LANGKAH KERJA SINGKAT")
for title, desc in [
    ("1. Pembuatan Proyek dan Konfigurasi Tema Gelap",
     "Membuat proyek Flutter baru bernama demo_flexible menggunakan perintah flutter create demo_flexible, lalu mengatur properti theme pada MaterialApp menjadi ThemeData.dark() agar latar belakang aplikasi tampil gelap."),
    ("2. Eksplorasi Percobaan 1 (Flexible) dan Percobaan 2 (Expanded)",
     "Menguji perbedaan perilaku properti flex dan fit (FlexFit.loose dan FlexFit.tight) pada widget KotakBiruJempolKecil di lib/percobaan1_flexible.dart, serta membandingkan widget Normal, Flexible, dan Expanded dalam Column pada lib/percobaan2_expanded.dart."),
    ("3. Penempatan Control Bar pada bottomNavigationBar",
     "Menyusun halaman MusicPlayerScreen dengan Scaffold yang menampilkan teks 'Pemutar Musik' di bagian body serta menempatkan Control Bar pada properti bottomNavigationBar."),
    ("4. Pembuatan Wadah Container Gelap",
     "Membungkus Control Bar menggunakan widget Container dengan warna latar Colors.black54 dan padding EdgeInsets.symmetric(horizontal: 8, vertical: 10) agar ikon tidak menempel ke tepi layar."),
    ("5. Distribusi Lima Tombol Kontrol dengan Expanded dan Flexible",
     "Menyusun Row berisi lima ikon berwarna putih (Icons.shuffle, Icons.skip_previous, Icons.play_circle_fill, Icons.skip_next, dan Icons.repeat). Empat tombol samping dibungkus Expanded (flex default 1) agar ruang terbagi merata, sedangkan tombol Play dibungkus Flexible(flex: 2, fit: FlexFit.tight) dengan ukuran ikon 64 agar tampil lebih besar dan menonjol."),
    ("6. Pengujian Otomatis dan Verifikasi Tampilan",
     "Menjalankan flutter analyze (0 issue), pengujian widget otomatis pada test/widget_test.dart (2 test lulus memverifikasi tema gelap, 5 ikon putih, dan alokasi ruang tombol Play yang lebih lebar), serta menjalankan build web untuk dokumentasi screenshot."),
]:
    titled(title, desc, bullet=False)

# ==================== 4.3 KODE PROGRAM ====================
heading("4.3. KODE PROGRAM")
para("Berikut adalah implementasi kode program lengkap tugas Control Bar pemutar musik pada lib/main.dart beserta perbandingan konsep Flexible dan Expanded:")

sub("a. Kode Utama Tugas Control Bar Pemutar Musik (lib/main.dart)")
code("""
import 'package:flutter/material.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Pemutar Musik',
      debugShowCheckedModeBanner: false,
      theme: ThemeData.dark(),
      home: const MusicPlayerScreen(),
    );
  }
}

class MusicPlayerScreen extends StatelessWidget {
  const MusicPlayerScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: const Center(
        child: Text(
          'Pemutar Musik',
          style: TextStyle(
            fontSize: 20,
            color: Colors.white70,
          ),
        ),
      ),
      bottomNavigationBar: Container(
        padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 10),
        color: Colors.black54,
        child: const Row(
          children: [
            Expanded(
              child: Icon(
                Icons.shuffle,
                color: Colors.white,
                size: 26,
              ),
            ),
            Expanded(
              child: Icon(
                Icons.skip_previous,
                color: Colors.white,
                size: 28,
              ),
            ),
            Flexible(
              flex: 2,
              fit: FlexFit.tight,
              child: Icon(
                Icons.play_circle_fill,
                color: Colors.white,
                size: 64,
              ),
            ),
            Expanded(
              child: Icon(
                Icons.skip_next,
                color: Colors.white,
                size: 28,
              ),
            ),
            Expanded(
              child: Icon(
                Icons.repeat,
                color: Colors.white,
                size: 26,
              ),
            ),
          ],
        ),
      ),
    );
  }
}
""")

sub("b. Ringkasan Proporsi Ruang pada Row Control Bar")
table([
    ["Tombol Kontrol", "Ikon", "Pembungkus Widget", "Nilai flex & fit", "Proporsi Ruang"],
    ["Shuffle", "Icons.shuffle", "Expanded", "flex: 1, tight", "1/6 lebar bar"],
    ["Previous", "Icons.skip_previous", "Expanded", "flex: 1, tight", "1/6 lebar bar"],
    ["Play (Utama)", "Icons.play_circle_fill", "Flexible", "flex: 2, FlexFit.tight", "2/6 (1/3) lebar bar"],
    ["Next", "Icons.skip_next", "Expanded", "flex: 1, tight", "1/6 lebar bar"],
    ["Repeat", "Icons.repeat", "Expanded", "flex: 1, tight", "1/6 lebar bar"],
], widths=[1.2, 1.4, 1.2, 1.3, 1.3])
para("Total bobot flex di dalam Row adalah 1 + 1 + 2 + 1 + 1 = 6 bagian. Dengan demikian, tombol Play memperoleh porsi ruang dua kali lipat dibandingkan masing-masing empat tombol lainnya, sementara keempat tombol samping terbagi sama rata di sisi kiri dan kanan.")

# ==================== 4.4 SCREENSHOT ====================
heading("4.4. HASIL DAN SCREENSHOT APLIKASI")
para("Aplikasi Control Bar pemutar musik berhasil dijalankan dengan tema gelap. Berikut tangkapan layar yang memperlihatkan tombol Play tampil lebih besar di tengah serta distribusi keempat tombol lainnya merata:")

image(os.path.join(base_dir, "screenshot_tugas_pemutar_musik.png"),
      "Gambar 4.1. Tampilan UI Pemutar Musik dengan Control Bar di bottomNavigationBar (4 tombol Expanded dan tombol Play Flexible flex: 2, tight)", width=2.4)

# ==================== 4.5 KESIMPULAN ====================
heading("4.5. KESIMPULAN")
for title, desc in [
    ("Distribusi Ruang Proporsional",
     "Kombinasi widget Row, Expanded, dan Flexible memungkinkan penyusunan tombol dengan ukuran berbeda dalam satu baris tanpa saling tumpang tindih, karena sisa ruang diatur otomatis sesuai rasio flex."),
    ("Perbedaan Flexible dan Expanded",
     "Flexible memberikan kebebasan memilih antara FlexFit.loose (mengikuti ukuran asli anak widget) dan FlexFit.tight (memaksa mengisi seluruh ruang bagiannya), sedangkan Expanded merupakan turunan Flexible yang langsung menggunakan FlexFit.tight secara bawaan."),
    ("Penerapan pada Control Bar Pemutar Musik",
     "Penggunaan Expanded pada tombol Shuffle, Previous, Next, dan Repeat serta Flexible(flex: 2, fit: FlexFit.tight) pada tombol Play menghasilkan tampilan kontrol musik yang simetris, responsif terhadap lebar layar, dan menonjolkan aksi utama."),
]:
    titled(title, desc, bullet=True)

# Simpan DOCX
docx_path1 = os.path.join(base_dir, "240605110084_Safri Firzan Sururi_Mobile Prak_Modul 4.docx")
docx_path2 = os.path.join(base_dir, "Laporan_Modul_04.docx")
doc.save(docx_path1)
print("Saved:", docx_path1)
doc.save(docx_path2)
print("Saved:", docx_path2)

# Ekspor PDF via Word COM
pdf_path1 = os.path.join(base_dir, "240605110084_Safri Firzan Sururi_Mobile Prak_Modul 4.pdf")
pdf_path2 = os.path.join(base_dir, "Laporan_Modul_04.pdf")

word = win32com.client.DispatchEx("Word.Application")
word.Visible = False
try:
    doc_word = word.Documents.Open(os.path.abspath(docx_path1), ReadOnly=True)
    try:
        doc_word.SaveAs(os.path.abspath(pdf_path1), FileFormat=17)
    finally:
        doc_word.Close(False)
    shutil.copyfile(pdf_path1, pdf_path2)
    print("Exported PDF:", pdf_path1)
    print("Copied PDF:", pdf_path2)
finally:
    word.Quit()
print("Selesai pembuatan laporan Modul 4!")
