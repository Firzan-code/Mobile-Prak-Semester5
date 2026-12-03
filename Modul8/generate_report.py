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
    hrun = hp.add_run("Laporan Praktikum Pemrograman Mobile — Modul VIII")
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
        if color:
            run.font.color.rgb = color

# ==================== COVER ====================
p_top = doc.add_paragraph()
p_top.add_run("LAPORAN PRAKTIKUM\nPEMROGRAMAN MOBILE")
set_para_font(p_top, font_size=16, bold=True, space_after=12, align=WD_ALIGN_PARAGRAPH.CENTER)

p_modul = doc.add_paragraph()
p_modul.add_run("MODUL VIII\nNAVIGASI ANTAR HALAMAN DENGAN MENGIRIMKAN ARGUMEN\nMENGGUNAKAN NAMED ROUTE")
set_para_font(p_modul, font_size=13, bold=True, space_after=18, align=WD_ALIGN_PARAGRAPH.CENTER)

p_tugas = doc.add_paragraph()
p_tugas.add_run("TUGAS:\nIMPLEMENTASI UI INFORMASI GAME DARI FREETOGAME REST API\nDENGAN SCREENARGUMENTS DAN NAMED ROUTE PADA FLUTTER")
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

# ==================== ISI LAPORAN ====================
p_h1 = doc.add_paragraph()
p_h1.add_run("8.1. TUJUAN PRAKTIKUM")
set_para_font(p_h1, font_size=13, bold=True, space_after=6)

tujuan_list = [
    "1. Memahami mekanisme pengiriman data objek antar halaman pada Flutter menggunakan properti arguments di Navigator.pushNamed().",
    "2. Memahami teknik ekstraksi data argumen di halaman penerima menggunakan ModalRoute.of(context)!.settings.arguments.",
    "3. Mampu merancang model data sederhana (Plain Old Dart Object / PODO) melalui class ScreenArguments untuk mengemas informasi multi-properti.",
    "4. Mampu mengintegrasikan konsumsi data eksternal dari FreeToGame REST API secara asinkron menggunakan paket HTTP pada StatefulWidget.",
    "5. Mengembangkan antarmuka pengguna yang menarik, responsif, dan konsisten dengan penanganan status pemuatan (CircularProgressIndicator) dan kompatibilitas lintas platform."
]

for t in tujuan_list:
    p_t = doc.add_paragraph()
    p_t.add_run(t)
    set_para_font(p_t, font_size=12, space_after=4, align=WD_ALIGN_PARAGRAPH.JUSTIFY)

p_h2 = doc.add_paragraph()
p_h2.paragraph_format.space_before = Pt(12)
p_h2.add_run("8.2. LANGKAH KERJA SINGKAT")
set_para_font(p_h2, font_size=13, bold=True, space_after=6)

langkah_steps = [
    ("1. Penyiapan Proyek & Penambahan Dependensi HTTP",
     "Membuat proyek Flutter baru bernama navigasi_argumen dan menambahkan paket http: ^1.6.0 ke berkas pubspec.yaml, dilanjutkan menjalankan perintah flutter pub get di terminal."),
    ("2. Pembuatan Model Data PODO (screen_arguments.dart)",
     "Mendefinisikan class ScreenArguments dengan properti cover, title, description, dan shortDesc beserta konstruktor parametrik untuk membawa data game utuh antar halaman."),
    ("3. Konfigurasi Routing & Tema pada lib/main.dart",
     "Mengonfigurasi tema Material 3 berwarna dasar biru (0xFF0081c9), transparent status bar melalui SystemChrome, serta mendaftarkan rute '/' untuk Home dan Tujuan.routeName ('/extractArguments') untuk halaman Tujuan."),
    ("4. Pengambilan Data API dan Pengiriman Argumen (lib/home.dart)",
     "Membuat StatefulWidget Home dengan fungsi asinkron getGame(id) yang mengambil endpoint https://www.freetogame.com/api/game?id=475. Data judul, thumbnail, genre, platform, publisher, dan tanggal rilis ditampilkan pada kartu putih elegan. Saat kartu ditekan (GestureDetector), objek ScreenArguments dioper ke Navigator.pushNamed()."),
    ("5. Ekstraksi Data dan Perancangan Halaman Detail (lib/tujuan.dart)",
     "Pada lib/tujuan.dart, data argumen diekstraksi melalui ModalRoute.of(context)!.settings.arguments as ScreenArguments. Menampilkan latar merah-oranye (0xFFF94A29), kartu putih memuat screenshot cover (ClipRRect), judul tebal, deskripsi naratif lengkap, serta tombol 'Kembali ke game' yang memicu Navigator.pop(context)."),
    ("6. Penanganan Kompatibilitas CORS & Pengujian Widget",
     "Menerapkan fungsi _formatImageUrl yang secara cerdas mendeteksi platform web (kIsWeb) untuk mengalirkan URL gambar melalui proxy CORS wsrv.nl, menjamin gambar tampil tanpa kendala di Chrome Web maupun Android/Windows. Ditutup dengan pengujian otomatis pada test/widget_test.dart yang lulus 100%.")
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

# Heading 3: SCREENSHOT
p_h3 = doc.add_paragraph()
p_h3.paragraph_format.space_before = Pt(12)
p_h3.paragraph_format.keep_with_next = True
p_h3.add_run("8.3. HASIL DAN SCREENSHOT APLIKASI")
set_para_font(p_h3, font_size=13, bold=True, space_after=6, align=WD_ALIGN_PARAGRAPH.LEFT)

p_scr_desc = doc.add_paragraph()
p_scr_desc.add_run("Aplikasi katalog informasi game telah berhasil dijalankan. Data game Genshin Impact dari FreeToGame API berhasil dimuat dan diteruskan secara mulus dari Halaman Home ke Halaman Detail. Berikut adalah bukti screenshot tampilan antarmuka aplikasi:")
set_para_font(p_scr_desc, font_size=12, space_after=8, align=WD_ALIGN_PARAGRAPH.JUSTIFY)

base_dir = r"C:\Users\Zann\OneDrive\Dokumen\Semester 5\Mobile Prak\Modul8"
img_home = os.path.join(base_dir, "screenshot_tugas_home.png")
img_detail = os.path.join(base_dir, "screenshot_tugas_detail.png")

if os.path.exists(img_home):
    p_img1 = doc.add_paragraph()
    p_img1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img1.paragraph_format.space_after = Pt(4)
    p_img1.add_run().add_picture(img_home, width=Inches(2.8))
    
    p_cap1 = doc.add_paragraph()
    r_cap1 = p_cap1.add_run("Gambar 1. Tampilan Halaman Home Menampilkan Kartu Game Genshin Impact dari FreeToGame API")
    r_cap1.italic = True
    set_para_font(p_cap1, font_size=10, italic=True, space_after=14, align=WD_ALIGN_PARAGRAPH.CENTER)

if os.path.exists(img_detail):
    p_img2 = doc.add_paragraph()
    p_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img2.paragraph_format.space_after = Pt(4)
    p_img2.add_run().add_picture(img_detail, width=Inches(2.8))
    
    p_cap2 = doc.add_paragraph()
    r_cap2 = p_cap2.add_run("Gambar 2. Tampilan Halaman Detail Menerima Argumen (Poster, Judul, dan Deskripsi Lengkap)")
    r_cap2.italic = True
    set_para_font(p_cap2, font_size=10, italic=True, space_after=16, align=WD_ALIGN_PARAGRAPH.CENTER)

# Heading 4: KESIMPULAN
p_h4 = doc.add_paragraph()
p_h4.paragraph_format.space_before = Pt(12)
p_h4.add_run("8.4. KESIMPULAN")
set_para_font(p_h4, font_size=13, bold=True, space_after=6)

kesimpulan_points = [
    ("Efektivitas Model PODO untuk Enkapsulasi Argumen",
     "Penggunaan model data PODO seperti ScreenArguments mempermudah pengelompokan banyak properti (teks, URL gambar, deskripsi) menjadi satu objek tunggal yang aman, bersih, dan bertipe data jelas saat dikirimkan antar rute."),
    ("Fleksibilitas Named Route dengan Parameter Arguments",
     "Mekanisme arguments pada Navigator.pushNamed() menghilangkan ketergantungan erat (tight coupling) antar widget karena halaman pengirim tidak perlu menginisialisasi widget tujuan secara langsung."),
    ("Pemanfaatan ModalRoute untuk Ekstraksi Data Dinamis",
     "Halaman penerima dapat membaca data argumen secara deklaratif melalui ModalRoute.of(context)!.settings.arguments, memisahkan logika UI detail dari sumber asal data."),
    ("Sinergi Asynchronous API dan Antarmuka Responsif",
     "Integrasi HTTP request asinkron dengan pengelolaan state pada StatefulWidget memungkinkan aplikasi memuat data jaringan di latar belakang tanpa menghambat responsivitas UI, didukung indikator visual CircularProgressIndicator selama proses pemuatan.")
]

for title, desc in kesimpulan_points:
    p_k = doc.add_paragraph()
    r_k = p_k.add_run("• " + title + ": ")
    r_k.bold = True
    p_k.add_run(desc)
    set_para_font(p_k, font_size=12, space_after=6, align=WD_ALIGN_PARAGRAPH.JUSTIFY)

out_docx = os.path.join(base_dir, "240605110084_Safri Firzan Sururi_Mobile Prak_Modul 8.docx")
doc.save(out_docx)
print("Successfully generated DOCX:", out_docx)

out_docx_alt = os.path.join(base_dir, "Laporan_Modul_08.docx")
doc.save(out_docx_alt)
print("Successfully generated copy DOCX:", out_docx_alt)
