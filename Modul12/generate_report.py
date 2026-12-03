import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os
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
    hrun = hp.add_run("Laporan Praktikum Pemrograman Mobile — Modul XII")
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

base_dir = r"C:\Users\Zann\OneDrive\Dokumen\Semester 5\Mobile Prak\Modul12"

cover("MODUL XII", "AKSES LOKASI DENGAN GPS DI FLUTTER",
      "APLIKASI LOKASI SAYA (lokasi_flutter) MENGGUNAKAN\nGEOLOCATOR, GEOCODING, DAN PERMISSION HANDLING")

heading("12.1. TUJUAN PRAKTIKUM")
for t in [
    "1. Memahami konsep pengambilan lokasi perangkat menggunakan GPS pada framework Flutter.",
    "2. Mampu mengakses koordinat latitude dan longitude perangkat secara real-time menggunakan paket geolocator.",
    "3. Mampu melakukan reverse geocoding untuk mengubah koordinat geografis menjadi informasi alamat yang dapat dibaca manusia (kelurahan, kecamatan, dan kota) menggunakan paket geocoding.",
    "4. Mampu menangani izin (permission) akses lokasi pada sistem operasi Android, termasuk penanganan kondisi denied dan deniedForever.",
    "5. Mampu membangun antarmuka pengguna interaktif dan responsif dengan StatefulWidget serta memanfaatkan setState() untuk memperbarui tampilan saat loading, sukses, maupun terjadi kesalahan (error).",
]:
    p = doc.add_paragraph(); p.add_run(t)
    set_para_font(p, font_size=12, space_after=4, align=WD_ALIGN_PARAGRAPH.JUSTIFY)

heading("12.2. LANGKAH KERJA SINGKAT")
for title, desc in [
    ("1. Pembuatan Proyek Baru",
     "Membuat proyek Flutter baru bernama lokasi_flutter menggunakan perintah flutter create lokasi_flutter."),
    ("2. Konfigurasi Izin Android (AndroidManifest.xml)",
     "Menambahkan izin ACCESS_FINE_LOCATION dan ACCESS_COARSE_LOCATION pada berkas AndroidManifest.xml di direktori android/app/src/main/ agar aplikasi berhak mengakses GPS dan lokasi jaringan."),
    ("3. Penambahan Dependensi (pubspec.yaml)",
     "Menambahkan dependensi google_fonts, geolocator, dan geocoding pada pubspec.yaml, lalu menjalankan flutter pub get untuk mengunduh paket."),
    ("4. Penyusunan Antarmuka dan Manajemen State",
     "Membuat MaterialApp berlatar tema indigo dengan font Poppins, serta halaman LocationScreen bertipe StatefulWidget yang memiliki variabel _isLoading, _errorMessage, _kecamatan, dan _kota."),
    ("5. Implementasi Logika _getLocation()",
     "Menyusun method asinkron _getLocation() yang memeriksa aktivasi layanan GPS, memeriksa status izin pengguna, mengambil koordinat saat ini, menjalankan reverse geocoding, serta mengamankan eksekusi melalui blok try-catch-finally."),
    ("6. Pengujian dan Verifikasi",
     "Melakukan verifikasi kode dengan flutter analyze dan membuat pengujian widget otomatis (flutter test) untuk memvalidasi empat kondisi utama: kondisi awal, kondisi loading, kondisi sukses, dan kondisi error."),
]:
    titled(title, desc, bullet=False)

heading("12.3. PENJELASAN KODE PROGRAM")

sub("a. Konfigurasi Dependensi (pubspec.yaml) dan Izin Android (AndroidManifest.xml)")
code("""
dependencies:
  flutter:
    sdk: flutter
  google_fonts: ^6.1.0
  geolocator: ^12.0.0
  geocoding: ^3.0.0
""")
code("""
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />
    <uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />
    <application ...>
        ...
    </application>
</manifest>""")
para("Sistem operasi Android mengkategorikan akses lokasi sebagai dangerous permission sehingga wajib dideklarasikan secara eksplisit dalam manifest. ACCESS_FINE_LOCATION memberikan akses ke satelit GPS dengan presisi tinggi, sedangkan ACCESS_COARSE_LOCATION memanfaatkan sinyal seluler dan Wi-Fi untuk menentukan posisi secara hemat daya.")

sub("b. Entry Point, Tema, dan Deklarasi State (lib/main.dart)")
code("""
import 'package:flutter/material.dart';
import 'package:google_fonts/google_fonts.dart';
import 'package:geolocator/geolocator.dart';
import 'package:geocoding/geocoding.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'Lokasi Saya',
      theme: ThemeData(
        primarySwatch: Colors.indigo,
        textTheme: GoogleFonts.poppinsTextTheme(
          Theme.of(context).textTheme,
        ),
      ),
      home: const LocationScreen(),
    );
  }
}

class LocationScreen extends StatefulWidget {
  const LocationScreen({super.key});

  @override
  State<LocationScreen> createState() => _LocationScreenState();
}

class _LocationScreenState extends State<LocationScreen> {
  String? _kecamatan;
  String? _kota;
  bool _isLoading = false;
  String? _errorMessage;
""")

sub("c. Fungsi _getLocation() dan Alur Pengambilan Lokasi (lib/main.dart)")
code("""
Future<void> _getLocation() async {
  // 1. Set status loading dan reset data lama
  setState(() {
    _isLoading = true;
    _errorMessage = null;
    _kecamatan = null;
    _kota = null;
  });

  try {
    // 2. Cek apakah layanan GPS aktif
    bool serviceEnabled = await Geolocator.isLocationServiceEnabled();
    if (!serviceEnabled) {
      throw Exception('Layanan lokasi tidak aktif. Mohon aktifkan GPS.');
    }

    // 3. Periksa izin akses lokasi
    LocationPermission permission = await Geolocator.checkPermission();
    if (permission == LocationPermission.denied) {
      permission = await Geolocator.requestPermission();
      if (permission == LocationPermission.denied) {
        throw Exception('Izin lokasi ditolak oleh pengguna.');
      }
    }
    if (permission == LocationPermission.deniedForever) {
      throw Exception('Izin lokasi ditolak permanen. Anda harus mengubahnya di pengaturan aplikasi.');
    }

    // 4. Ambil posisi perangkat dengan akurasi tinggi
    Position position = await Geolocator.getCurrentPosition(
        desiredAccuracy: LocationAccuracy.high);

    // 5. Reverse geocoding: koordinat -> informasi alamat
    List<Placemark> placemarks =
        await placemarkFromCoordinates(position.latitude, position.longitude);

    if (placemarks.isNotEmpty) {
      Placemark place = placemarks[0];
      if (!mounted) return;
      setState(() {
        _kecamatan = place.subLocality ?? place.locality ?? '-';
        _kota = place.subAdministrativeArea ?? place.administrativeArea ?? '-';
      });
    } else {
      throw Exception('Tidak dapat menemukan informasi alamat.');
    }
  } catch (e) {
    if (!mounted) return;
    setState(() {
      _errorMessage = e.toString().replaceAll("Exception: ", "");
    });
  } finally {
    if (mounted) {
      setState(() {
        _isLoading = false;
      });
    }
  }
}""")
para("Fungsi _getLocation() merupakan jantung dari aplikasi ini yang dieksekusi secara asinkron (async/await). Alur kerjanya terbagi menjadi tujuh tahap sistematis: (1) Menyetel _isLoading = true dan mereset nilai sebelumnya menggunakan setState(); (2) Memeriksa kesiapan perangkat keras GPS melalui Geolocator.isLocationServiceEnabled(); (3) Memeriksa dan meminta izin lokasi secara berjenjang, menangani penolakan sementara maupun permanen; (4) Mengambil posisi koordinat saat ini dengan akurasi tinggi; (5) Mengubah pasangan koordinat menjadi daftar objek Placemark melalui reverse geocoding; (6) Menangkap segala bentuk pengecualian di blok catch agar aplikasi tidak berhenti mendadak (crash); serta (7) Memastikan _isLoading dikembalikan menjadi false pada blok finally agar tombol dapat ditekan kembali.")

sub("d. Peran Variabel State dan Mekanisme setState()")
table([
    ["Variabel State", "Tipe Data", "Peran & Fungsi dalam Aplikasi"],
    ["_isLoading", "bool", "Menandai proses pengambilan lokasi sedang berlangsung. Mengatur kemunculan CircularProgressIndicator dan menonaktifkan tombol agar tidak terjadi request ganda."],
    ["_errorMessage", "String?", "Menampung pesan kegagalan (misalnya GPS mati, izin ditolak, atau koneksi gagal) yang akan dicetak dengan teks berwarna merah."],
    ["_kecamatan", "String?", "Menyimpan nama kelurahan atau kecamatan yang diperoleh dari properti subLocality hasil reverse geocoding."],
    ["_kota", "String?", "Menyimpan nama kota atau kabupaten yang diperoleh dari properti subAdministrativeArea."],
], widths=[1.5, 1.2, 3.7])
para("Metode setState() memberi tahu framework Flutter bahwa state internal widget telah mengalami perubahan. Ketika setState() dipanggil, Flutter akan menjadwalkan proses build() ulang pada widget LocationScreen sehingga tampilan antarmuka segera disesuaikan secara reaktif terhadap kondisi terbaru dari keempat variabel state di atas.")

sub("e. Antarmuka Pengguna Responsif (lib/main.dart)")
code("""
Card(
  elevation: 4.0,
  shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12.0)),
  child: Container(
    padding: const EdgeInsets.symmetric(vertical: 32.0, horizontal: 10.0),
    child: _isLoading
        ? const Center(child: CircularProgressIndicator())
        : (_errorMessage != null)
            ? Text(_errorMessage!, textAlign: TextAlign.center, style: const TextStyle(color: Colors.red))
            : (_kecamatan == null && _kota == null)
                ? const Text('Tekan tombol untuk menampilkan lokasi.', textAlign: TextAlign.center)
                : Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text('Kelurahan/Kecamatan: $_kecamatan', style: const TextStyle(fontSize: 16, fontWeight: FontWeight.bold)),
                      const SizedBox(height: 10),
                      Text('Kota: $_kota', style: const TextStyle(fontSize: 16, fontWeight: FontWeight.bold)),
                    ],
                  ),
  ),
),
const SizedBox(height: 40),
ElevatedButton(
  onPressed: _isLoading ? null : _getLocation,
  style: ElevatedButton.styleFrom(
    backgroundColor: const Color(0xFF1A237E),
    padding: const EdgeInsets.symmetric(vertical: 16.0),
  ),
  child: const Text('TAMPILKAN LOKASI SAAT INI', style: TextStyle(color: Colors.white, fontSize: 16)),
)""")
para("Struktur antarmuka menggunakan widget Card dengan sudut membulat (borderRadius 12.0) dan elevasi bayangan 4.0. Konten di dalam Card dirender secara kondisional berdasarkan state. Tombol ElevatedButton memiliki pengaman khusus yaitu onPressed: _isLoading ? null : _getLocation, sehingga otomatis dinonaktifkan saat pengambilan data sedang berjalan.")

heading("12.4. HASIL DAN SCREENSHOT APLIKASI")
para("Aplikasi lokasi_flutter berhasil diimplementasikan, dikompilasi, dan diuji pada empat kondisi antarmuka berikut:")

image(os.path.join(base_dir, "screenshot_lokasi_awal.png"),
      "Gambar 12.1. Tampilan awal aplikasi: Tombol aktif dan Card menampilkan teks petunjuk awal", width=2.4)

image(os.path.join(base_dir, "screenshot_lokasi_loading.png"),
      "Gambar 12.2. Tampilan saat proses pengambilan lokasi: Spinner CircularProgressIndicator aktif dan tombol dinonaktifkan", width=2.4)

image(os.path.join(base_dir, "screenshot_lokasi_sukses.png"),
      "Gambar 12.3. Tampilan saat lokasi berhasil diperoleh: Informasi Kelurahan/Kecamatan dan Kota tampil di dalam Card", width=2.4)

image(os.path.join(base_dir, "screenshot_lokasi_error.png"),
      "Gambar 12.4. Tampilan saat terjadi kesalahan: Pesan error berwarna merah muncul ketika GPS dinonaktifkan atau izin ditolak", width=2.4)

doc.add_page_break()
heading("12.5. KESIMPULAN")
for title, desc in [
    ("Integrasi Geolocator dan Geocoding",
     "Kombinasi paket geolocator dan geocoding pada Flutter terbukti efektif untuk memperoleh posisi koordinat GPS presisi tinggi dan langsung mengonversinya menjadi data alamat yang mudah dipahami manusia tanpa memerlukan konfigurasi native yang rumit."),
    ("Manajemen Izin dan Keamanan",
     "Penanganan izin berjenjang (denied dan deniedForever) serta deklarasi ACCESS_FINE_LOCATION dan ACCESS_COARSE_LOCATION pada AndroidManifest merupakan syarat mutlak agar aplikasi mematuhi standar privasi sistem operasi modern."),
    ("Reaktivitas State dengan setState()",
     "Penggunaan setState() memungkinkan antarmuka berganti secara mulus antara status awal, loading spinner, hasil alamat sukses, dan pesan kesalahan tanpa memerlukan arsitektur state management eksternal yang berlebihan untuk cakupan satu halaman."),
    ("Ketahanan Aplikasi (Robustness)",
     "Pemanfaatan blok try-catch-finally menjamin bahwa seluruh potensi kegagalan hardware atau penolakan pengguna dapat dimitigasi secara elegan, menjaga kestabilan aplikasi dari kemungkinan force close."),
]:
    titled(title, desc, bullet=True)

# Simpan DOCX
docx_path1 = os.path.join(base_dir, "240605110084_Safri Firzan Sururi_Mobile Prak_Modul 12.docx")
docx_path2 = os.path.join(base_dir, "Laporan_Modul_12.docx")
doc.save(docx_path1)
print("Saved:", docx_path1)
doc.save(docx_path2)
print("Saved:", docx_path2)

# Ekspor ke PDF via Word COM
pdf_path1 = os.path.join(base_dir, "240605110084_Safri Firzan Sururi_Mobile Prak_Modul 12.pdf")
pdf_path2 = os.path.join(base_dir, "Laporan_Modul_12.pdf")

word = win32com.client.Dispatch("Word.Application")
word.Visible = False
try:
    doc_word = word.Documents.Open(os.path.abspath(docx_path1))
    doc_word.SaveAs(os.path.abspath(pdf_path1), FileFormat=17) # 17 = wdFormatPDF
    doc_word.Close()
    print("Exported PDF:", pdf_path1)

    import shutil
    shutil.copyfile(pdf_path1, pdf_path2)
    print("Copied PDF:", pdf_path2)
finally:
    word.Quit()
print("Selesai pembuatan laporan Modul 12!")
