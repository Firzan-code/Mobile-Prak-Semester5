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
    hrun = hp.add_run("Laporan Praktikum Pemrograman Mobile — Modul XI")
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

base_dir = r"C:\Users\Zann\OneDrive\Dokumen\Semester 5\Mobile Prak\Modul11"

cover("MODUL XI", "MANAJEMEN STATE DENGAN GETX",
      "APLIKASI TASBIH DIGITAL (tasbih_getx) MENGGUNAKAN\nGETXCONTROLLER, VARIABEL REAKTIF .obs, DAN OBX")

heading("11.1. TUJUAN PRAKTIKUM")
for t in [
    "1. Memahami konsep state management dan keterbatasan setState() pada aplikasi yang berkembang.",
    "2. Mampu menggunakan paket GetX untuk memisahkan logika bisnis (controller) dari tampilan (view).",
    "3. Mampu membuat variabel reaktif dengan .obs dan memperbarui UI secara otomatis menggunakan widget Obx.",
    "4. Mampu mendaftarkan controller dengan dependency injection Get.put().",
    "5. Mampu mengimplementasikan ulang aplikasi Tasbih Digital (Modul 9) menggunakan GetX dan membandingkannya dengan pendekatan setState().",
]:
    p = doc.add_paragraph(); p.add_run(t)
    set_para_font(p, font_size=12, space_after=4, align=WD_ALIGN_PARAGRAPH.JUSTIFY)

heading("11.2. LANGKAH KERJA")
for title, desc in [
    ("1. Membuat Proyek dan Menambahkan Dependensi",
     "Membuat proyek baru dengan flutter create tasbih_getx, lalu menambahkan paket get dan simple_circular_progress_bar ke pubspec.yaml (flutter pub add get simple_circular_progress_bar)."),
    ("2. Menyusun Struktur Folder",
     "Membuat folder model/, view/, dan viewmodel/ di dalam lib/ untuk memisahkan data, tampilan, dan logika."),
    ("3. Membuat Controller (lib/viewmodel/tasbih_controller.dart)",
     "Membuat kelas TasbihController yang mewarisi GetxController dengan variabel reaktif counter dan progress (0.0.obs), batas maxCount = 33, serta method incrementCounter() dan resetCounter()."),
    ("4. Membuat Halaman Home (lib/view/home.dart)",
     "Membuat StatelessWidget Home yang mendaftarkan controller dengan Get.put(TasbihController()). Angka hitungan (fontSize 250) dan LinearProgressIndicator dibungkus Obx agar ter-update otomatis. Tombol fingerprint (InkWell) memanggil incrementCounter dan FloatingActionButton memanggil resetCounter."),
    ("5. Mengganti MaterialApp menjadi GetMaterialApp (lib/main.dart)",
     "Mengganti MaterialApp dengan GetMaterialApp agar fitur GetX aktif, serta mengatur tema dengan ColorScheme.fromSeed berwarna hijau."),
    ("6. Pengujian dan Menjalankan Aplikasi",
     "Menulis test/widget_test.dart untuk menguji batas 33 hitungan, nilai progress, dan fungsi reset. flutter analyze menghasilkan 0 issues dan flutter test lolos. Aplikasi dijalankan lalu diambil screenshot kondisi awal, saat bertambah, dan setelah di-reset."),
]:
    titled(title, desc)

heading("11.3. PENJELASAN KODE UTAMA")
sub("a. Controller dan Variabel Reaktif .obs (lib/viewmodel/tasbih_controller.dart)")
code("""
class TasbihController extends GetxController {
  var counter = 0.0.obs;
  var progress = 0.0.obs;

  final double maxCount = 33;

  void incrementCounter() {
    if (counter < maxCount) {
      counter.value++;
      progress.value = (counter.value / maxCount) * 100;
    }
  }

  void resetCounter() {
    counter.value = 0;
    progress.value = 0;
  }
}""")
para("TasbihController adalah tempat seluruh state dan logika tasbih. Akhiran .obs mengubah nilai biasa (double) menjadi objek reaktif RxDouble yang dapat diamati. Setiap kali properti .value diubah, GetX otomatis memberi tahu widget yang sedang mengamatinya. incrementCounter() menaikkan hitungan selama belum mencapai 33 dan menghitung persentase progres, sedangkan resetCounter() mengembalikan kedua nilai ke 0. Controller ini sama sekali tidak bergantung pada widget, sehingga mudah diuji secara terpisah.")

sub("b. Dependency Injection dan Widget Obx (lib/view/home.dart)")
code("""
class Home extends StatelessWidget {
  Home({super.key});

  final TasbihController controller = Get.put(TasbihController());

  @override
  Widget build(BuildContext context) {
    ...
    Obx(() => Text(
          '${controller.counter.value.round()}',
          style: const TextStyle(fontSize: 250),
        )),
    Obx(() => LinearProgressIndicator(
          value: controller.progress.value / 100,
          color: Colors.amberAccent.shade400,
          minHeight: 15,
        )),
    InkWell(
      onTap: controller.incrementCounter,
      child: ... Icon(Icons.fingerprint, size: 100),
    ),
    ...
    floatingActionButton: FloatingActionButton(
      onPressed: controller.resetCounter,
      child: const Icon(Icons.refresh_outlined),
    ),
  }
}""")
para("Get.put() membuat instance TasbihController sekaligus mendaftarkannya ke dependency injection GetX, sehingga controller dapat diakses dari mana saja (Get.find). Karena state disimpan di controller, halaman Home cukup berupa StatelessWidget. Widget Obx(() => ...) mengamati variabel reaktif yang dipakai di dalamnya; ketika counter atau progress berubah, hanya widget di dalam Obx yang di-rebuild, bukan seluruh halaman. Tombol fingerprint dan FAB langsung memanggil method controller tanpa setState().")

sub("c. GetMaterialApp (lib/main.dart)")
code("""
return GetMaterialApp(
  debugShowCheckedModeBanner: false,
  title: 'Tasbih Digital GetX',
  theme: ThemeData(
    colorScheme: ColorScheme.fromSeed(seedColor: Colors.green),
    useMaterial3: true,
  ),
  home: Home(),
);""")
para("GetMaterialApp adalah pengganti MaterialApp yang mengaktifkan fitur GetX seperti navigasi tanpa context (Get.to), snackbar/dialog, dan manajemen dependensi. Untuk manajemen state dengan Obx sebenarnya MaterialApp biasa sudah cukup, tetapi GetMaterialApp tetap digunakan sesuai modul agar seluruh fitur GetX siap dipakai.")

heading("11.4. PERBANDINGAN setState() (MODUL 9) DAN GETX (MODUL 11)")
table([
    ["Aspek", "setState() – Modul 9", "GetX – Modul 11"],
    ["Jenis widget", "Wajib StatefulWidget + kelas State", "Cukup StatelessWidget"],
    ["Lokasi state & logika", "Bercampur dengan kode UI di kelas State", "Terpisah di TasbihController (viewmodel)"],
    ["Cara update UI", "Memanggil setState(() {...}) secara manual", "Otomatis saat nilai .obs berubah"],
    ["Cakupan rebuild", "Seluruh method build() di-rebuild", "Hanya widget di dalam Obx"],
    ["Progress bar", "ValueNotifier<double> + initState/dispose", "Variabel progress.obs, tanpa dispose manual"],
    ["Berbagi state antar halaman", "Harus dioper lewat constructor/callback", "Get.find() dari halaman mana pun"],
    ["Pengujian", "Perlu widget test", "Controller dapat diuji dengan unit test biasa"],
    ["Cocok untuk", "Aplikasi/fitur kecil", "Aplikasi menengah hingga besar"],
], widths=[1.4, 2.0, 2.0])
para("Kedua aplikasi menghasilkan perilaku yang sama (hitungan maksimal 33 dengan indikator progres), tetapi pendekatan GetX membuat kode tampilan lebih bersih, logika lebih mudah diuji, dan proses rebuild lebih efisien karena hanya bagian yang berubah yang digambar ulang.")

heading("11.5. HASIL DAN SCREENSHOT APLIKASI")
para("Aplikasi tasbih_getx berhasil dijalankan. Berikut bukti tampilan counter dan progress bar pada tiga kondisi:")
image(os.path.join(base_dir, "screenshot_tasbih_awal.png"), "Gambar 1. Kondisi awal: counter 0 dan progress bar kosong", width=2.4)
image(os.path.join(base_dir, "screenshot_tasbih_hitung.png"), "Gambar 2. Setelah 11 ketukan: counter 11 dan progress bar terisi sepertiga (11/33)", width=2.4)
image(os.path.join(base_dir, "screenshot_tasbih_reset.png"), "Gambar 3. Setelah tombol reset ditekan: counter dan progress bar kembali ke 0", width=2.4)

heading("11.6. KESIMPULAN")
for title, desc in [
    ("Pemisahan Logika dan Tampilan", "GetxController memisahkan state dan logika bisnis dari UI, sehingga halaman cukup berupa StatelessWidget dan struktur kode mengikuti pola MVVM."),
    ("Reaktivitas .obs dan Obx", "Variabel .obs menjadikan data dapat diamati, dan widget Obx otomatis melakukan rebuild hanya pada bagian yang berubah tanpa perlu memanggil setState()."),
    ("Dependency Injection Get.put()", "Get.put() menyediakan satu instance controller yang dapat diakses dari berbagai halaman, memudahkan berbagi state di aplikasi yang lebih besar."),
    ("Perbandingan dengan setState()", "setState() tetap praktis untuk state lokal yang sederhana, tetapi GetX lebih efisien, lebih mudah diuji, dan lebih mudah dirawat ketika jumlah state dan halaman bertambah."),
]:
    titled(title, desc, bullet=True)

save(base_dir, 11)
