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
    hrun = hp.add_run("Laporan Praktikum Pemrograman Mobile — Modul IX")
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
p_modul.add_run("MODUL IX\nSTATEFULWIDGET DAN MANAJEMEN STATE SEDERHANA")
set_para_font(p_modul, font_size=13, bold=True, space_after=18, align=WD_ALIGN_PARAGRAPH.CENTER)

p_tugas = doc.add_paragraph()
p_tugas.add_run("TUGAS:\nIMPLEMENTASI APLIKASI TASBIH DIGITAL DENGAN CIRCULAR PROGRESS BAR\nMENGGUNAKAN STATEFULWIDGET DAN VALUENOTIFIER PADA FLUTTER")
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
p_h1.add_run("9.1. TUJUAN PRAKTIKUM")
set_para_font(p_h1, font_size=13, bold=True, space_after=6)

tujuan_list = [
    "1. Memahami konsep dasar StatefulWidget dalam framework Flutter serta perbedaannya dengan StatelessWidget.",
    "2. Memahami siklus hidup (lifecycle) dari StatefulWidget, meliputi fase initState(), build(), dan dispose().",
    "3. Mampu menggunakan pemanggilan fungsi setState() untuk memicu rendering ulang (rebuild) antarmuka saat nilai state berubah.",
    "4. Mengimplementasikan pustaka eksternal simple_circular_progress_bar dan objek ValueNotifier<double> untuk menganimasikan indikator progres lingkaran secara real-time.",
    "5. Mengembangkan aplikasi utilitas ibadah (Tasbih Digital) interaktif dengan batas siklus maksimum 33 hitungan, tombol sentuh sidik jari (InkWell), dan tombol reset FloatingActionButton."
]

for t in tujuan_list:
    p_t = doc.add_paragraph()
    p_t.add_run(t)
    set_para_font(p_t, font_size=12, space_after=4, align=WD_ALIGN_PARAGRAPH.JUSTIFY)

p_h2 = doc.add_paragraph()
p_h2.paragraph_format.space_before = Pt(12)
p_h2.add_run("9.2. LANGKAH KERJA SINGKAT")
set_para_font(p_h2, font_size=13, bold=True, space_after=6)

langkah_steps = [
    ("1. Penyiapan Proyek & Pendaftaran Dependensi",
     "Membuat proyek Flutter baru bernama tasbih_app dan menambahkan paket simple_circular_progress_bar: ^1.0.2 ke berkas pubspec.yaml, kemudian menjalankan flutter pub get."),
    ("2. Eksplorasi Counter App (Percobaan 1)",
     "Mengimplementasikan counter dasar pada lib/percobaan1_counter.dart dengan variabel _counter bertipe int. Method _incrementCounter() dan _decrementCounter() memanggil setState() untuk menambah dan mengurangi angka saat tombol ditekan."),
    ("3. Eksplorasi Like Button Toggle (Percobaan 2)",
     "Mengimplementasikan state toggle boolean pada lib/percobaan2_like_button.dart. Variabel _isLiked memicu perubahan warna ikon hati antara merah menyala (favorite) dan abu-abu (favorite_border) beserta pembaruan jumlah _likeCount."),
    ("4. Perancangan Arsitektur State Tasbih Digital (lib/main.dart)",
     "Membangun StatefulWidget MyApp dengan variabel state counter bertipe double dan _valueNotifier bertipe ValueNotifier<double>. Menginisialisasi nilai 0.0 pada initState() serta membersihkan resource pada dispose() guna mencegah memory leak."),
    ("5. Implementasi Logika Penghitungan & Reset",
     "Mendefinisikan fungsi incrementCounter() dengan validasi if (counter < 33) yang menaikkan counter dan menghitung persentase _valueNotifier.value = (counter / 33) * 100. Fungsi resetCounter() mengembalikan counter ke 0 dan mereset busur progres."),
    ("6. Perancangan Desain Antarmuka Tasbih",
     "Menyusun tata letak di Scaffold berlatar hijau lembut (0xFF77D291), AppBar flat, indikator teks angka, SimpleCircularProgressBar berdiameter 260 dengan warna kuning cerah (Colors.amberAccent.shade400), tombol besar sidik jari InkWell, dan FloatingActionButton putih untuk tombol reset. Pengujian otomatis pada test/widget_test.dart berhasil memverifikasi seluruh interaksi.")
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
p_h3.add_run("9.3. HASIL DAN SCREENSHOT APLIKASI")
set_para_font(p_h3, font_size=13, bold=True, space_after=6, align=WD_ALIGN_PARAGRAPH.LEFT)

p_scr_desc = doc.add_paragraph()
p_scr_desc.add_run("Aplikasi Tasbih Digital berbasis StatefulWidget telah berhasil dijalankan dan diuji interaksinya. Berikut adalah bukti screenshot tampilan antarmuka saat kondisi awal dan saat hitungan dzikir sedang berjalan:")
set_para_font(p_scr_desc, font_size=12, space_after=8, align=WD_ALIGN_PARAGRAPH.JUSTIFY)

base_dir = r"C:\Users\Zann\OneDrive\Dokumen\Semester 5\Mobile Prak\Modul9"
img_awal = os.path.join(base_dir, "screenshot_tugas_tasbih.png")
img_hitung = os.path.join(base_dir, "screenshot_tugas_tasbih_hitung.png")

if os.path.exists(img_awal):
    p_img1 = doc.add_paragraph()
    p_img1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img1.paragraph_format.space_after = Pt(4)
    p_img1.add_run().add_picture(img_awal, width=Inches(2.8))
    
    p_cap1 = doc.add_paragraph()
    r_cap1 = p_cap1.add_run("Gambar 1. Tampilan Tasbih Digital pada Kondisi Awal (Hitungan 0)")
    r_cap1.italic = True
    set_para_font(p_cap1, font_size=10, italic=True, space_after=14, align=WD_ALIGN_PARAGRAPH.CENTER)

if os.path.exists(img_hitung):
    p_img2 = doc.add_paragraph()
    p_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img2.paragraph_format.space_after = Pt(4)
    p_img2.add_run().add_picture(img_hitung, width=Inches(2.8))
    
    p_cap2 = doc.add_paragraph()
    r_cap2 = p_cap2.add_run("Gambar 2. Tampilan Tasbih Digital saat Digunakan (Hitungan 7 dengan Busur Progres Kuning)")
    r_cap2.italic = True
    set_para_font(p_cap2, font_size=10, italic=True, space_after=16, align=WD_ALIGN_PARAGRAPH.CENTER)

# Heading 4: KESIMPULAN
p_h4 = doc.add_paragraph()
p_h4.paragraph_format.space_before = Pt(12)
p_h4.add_run("9.4. KESIMPULAN")
set_para_font(p_h4, font_size=13, bold=True, space_after=6)

kesimpulan_points = [
    ("Dinamika Antarmuka Melalui StatefulWidget",
     "StatefulWidget menjadi fondasi krusial dalam Flutter untuk merespons masukan pengguna. Berbeda dengan StatelessWidget yang bersifat statis, StatefulWidget memisahkan konfigurasi widget dari instance State yang dapat bertahan dan berubah nilainya sepanjang runtime."),
    ("Peran Krusial setState() dalam Siklus Rebuild",
     "Method setState() berfungsi sebagai jembatan komunikasi yang memberi sinyal kepada framework Flutter bahwa struktur internal data telah berubah, sehingga framework segera menjadwalkan eksekusi ulang method build() untuk memperbarui tampilan visual secara sinkron."),
    ("Integrasi Efisien dengan ValueNotifier",
     "Penggunaan ValueNotifier<double> sangat ampuh untuk mengontrol widget animasi atau visualizer seperti Circular Progress Bar secara terpisah tanpa harus membebani widget tree secara keseluruhan."),
    ("Pentingnya Manajemen Lifecycle (initState dan dispose)",
     "Inisialisasi objek notifier pada initState() dan pembersihannya pada dispose() merupakan best practice dalam pengembangan aplikasi mobile Flutter guna mencegah kebocoran memori (memory leak) dan menjaga performa aplikasi tetap optimal.")
]

for title, desc in kesimpulan_points:
    p_k = doc.add_paragraph()
    r_k = p_k.add_run("• " + title + ": ")
    r_k.bold = True
    p_k.add_run(desc)
    set_para_font(p_k, font_size=12, space_after=6, align=WD_ALIGN_PARAGRAPH.JUSTIFY)

out_docx = os.path.join(base_dir, "240605110084_Safri Firzan Sururi_Mobile Prak_Modul 9.docx")
doc.save(out_docx)
print("Successfully generated DOCX:", out_docx)

out_docx_alt = os.path.join(base_dir, "Laporan_Modul_09.docx")
doc.save(out_docx_alt)
print("Successfully generated copy DOCX:", out_docx_alt)
