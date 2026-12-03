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
    hrun = hp.add_run("Laporan Praktikum Pemrograman Mobile — Modul XIII")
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

def image(path, caption, width=2.3):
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

base_dir = r"C:\Users\Zann\OneDrive\Dokumen\Semester 5\Mobile Prak\Modul13"

cover("MODUL XIII", "OPERASI CRUD DI FLUTTER DENGAN REST API",
      "APLIKASI CRUD CLIENT-SERVER (flutter_crud_api)\nMENGGUNAKAN PAKET HTTP, REST API JSONPLACEHOLDER, DAN STATE MANAGEMENT")

heading("13.1. TUJUAN PRAKTIKUM")
for t in [
    "1. Memahami konsep dasar siklus operasi CRUD (Create, Read, Update, Delete) dalam konteks rekayasa aplikasi mobile.",
    "2. Memahami arsitektur client-server dan mekanisme protokol REST API sebagai penghubung komunikasi antara aplikasi Flutter dan backend server.",
    "3. Mampu menggunakan paket http di Flutter untuk mengirimkan berbagai jenis permintaan jaringan (POST, PUT, DELETE) dengan header dan payload JSON yang sesuai.",
    "4. Mengelola alur pemrosesan asinkron (asynchronous) menggunakan kata kunci async dan await agar aplikasi tetap responsif saat menunggu balasan server.",
    "5. Melakukan serialisasi dan deserialisasi data dari format JSON menjadi objek Dart (Model Class Post).",
    "6. Mengelola state aplikasi secara dinamis pada StatefulWidget menggunakan setState() untuk memanipulasi tampilan data.",
    "7. Membangun antarmuka pengguna interaktif yang menggabungkan Scaffold, Card, AlertDialog, TextField, SnackBar, dan PopupMenuButton.",
]:
    p = doc.add_paragraph(); p.add_run(t)
    set_para_font(p, font_size=12, space_after=4, align=WD_ALIGN_PARAGRAPH.JUSTIFY)

heading("13.2. LANGKAH KERJA SINGKAT")
for title, desc in [
    ("1. Inisialisasi Proyek",
     "Membuat proyek baru dengan nama flutter_crud_api melalui perintah flutter create flutter_crud_api."),
    ("2. Konfigurasi Dependensi (pubspec.yaml)",
     "Menambahkan dependensi http (komunikasi HTTP), intl (pemformatan tanggal/waktu), dan google_fonts pada pubspec.yaml, lalu mengeksekusi flutter pub get."),
    ("3. Perancangan Model Data (Model Class Post)",
     "Mendefinisikan blueprint kelas Post yang memiliki properti id, userId, title, body, dan createdAt serta factory constructor Post.fromJson()."),
    ("4. Pembuatan Entry Point dan Tema Aplikasi",
     "Menyusun kelas MyApp dengan MaterialApp bertema indigo dan font Google Montserrat untuk tampilan judul AppBar."),
    ("5. Implementasi Method Komunikasi HTTP",
     "Membangun fungsi asinkron createPost() untuk metode POST ke endpoint /posts, updatePost() untuk metode PUT ke /posts/1, dan deletePost() untuk metode DELETE ke /posts/$id."),
    ("6. Pembuatan Komponen Dialog Interaktif",
     "Menyusun AlertDialog untuk input data baru (showAddPostDialog), formulir pembaruan data yang terisi nilai sebelumnya (showUpdatePostDialog), dan dialog konfirmasi penghapusan (showDeleteConfirmationDialog)."),
    ("7. Penyajian Data pada Widget Card dan Menu Aksi",
     "Menampilkan data post aktif di dalam Card yang dilengkapi menu PopupMenuButton (opsi Update dan Delete), serta memberi notifikasi SnackBar untuk setiap operasi yang berhasil atau gagal."),
    ("8. Pengujian dan Verifikasi Mutu",
     "Menjalankan flutter analyze dan pengujian widget otomatis (flutter test) dengan MockClient untuk memverifikasi alur CRUD secara menyeluruh."),
]:
    titled(title, desc, bullet=False)

heading("13.3. PENJELASAN KODE PROGRAM")

sub("a. Model Class Post dan Parsing JSON (lib/main.dart)")
code("""
class Post {
  final int id;
  final int userId;
  final String title;
  final String body;
  final DateTime createdAt;

  Post({
    required this.id,
    required this.userId,
    required this.title,
    required this.body,
    required this.createdAt,
  });

  factory Post.fromJson(Map<String, dynamic> json) {
    return Post(
      id: json['id'],
      userId: json['userId'] ?? 1,
      title: json['title'],
      body: json['body'],
      createdAt: DateTime.now(),
    );
  }
}""")
para("Kelas Post berperan sebagai objek penampung data (Data Transfer Object) yang memastikan type safety dalam aplikasi Dart. Factory constructor Post.fromJson menerima Map<String, dynamic> dari respons JSON server dan memetakannya ke atribut objek. Properti createdAt dicatat menggunakan DateTime.now() saat data diterima di perangkat klien untuk menandai stempel waktu lokal pencatatan.")

sub("b. Operasi Create (POST) ke REST API")
code("""
Future<void> createPost(String title, String body) async {
  final url = Uri.parse('https://jsonplaceholder.typicode.com/posts');

  try {
    final response = await _client.post(
      url,
      headers: {'Content-type': 'application/json; charset=UTF-8'},
      body: jsonEncode({'title': title, 'body': body, 'userId': 1}),
    );

    if (!mounted) return;

    if (response.statusCode == 201) {
      final data = jsonDecode(response.body);
      setState(() {
        createdPost = Post.fromJson(data);
      });
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Post berhasil ditambahkan!'), backgroundColor: Colors.green),
      );
    } else {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Gagal menambahkan post'), backgroundColor: Colors.red),
      );
    }
  } catch (e) {
    if (!mounted) return;
    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(content: Text('Error: $e'), backgroundColor: Colors.red),
    );
  }
}""")
para("Method createPost() mengirimkan HTTP POST berisi judul (nama), isi (pekerjaan), dan userId ke endpoint /posts. Header Content-type diatur ke application/json agar server dapat mengenali format data. Status code 201 (Created) menandakan bahwa server telah berhasil memproses pembuatan data baru, yang kemudian disimpan ke variabel state createdPost menggunakan setState().")

sub("c. Operasi Update (PUT) ke REST API")
code("""
Future<void> updatePost(int id, String title, String body) async {
  final url = Uri.parse('https://jsonplaceholder.typicode.com/posts/1');

  try {
    final response = await _client.put(
      url,
      headers: {'Content-type': 'application/json; charset=UTF-8'},
      body: jsonEncode({
        'id': 1,
        'title': title,
        'body': body,
        'userId': 1,
      }),
    );

    if (!mounted) return;

    if (response.statusCode == 200) {
      final data = jsonDecode(response.body);
      setState(() {
        createdPost = Post(
          id: data['id'] ?? 1,
          userId: data['userId'] ?? createdPost?.userId ?? 1,
          title: data['title'] ?? title,
          body: data['body'] ?? body,
          createdAt: createdPost?.createdAt ?? DateTime.now(),
        );
      });
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Post berhasil diupdate!'), backgroundColor: Colors.green),
      );
    } else {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Gagal mengupdate post'), backgroundColor: Colors.red),
      );
    }
  } catch (e) {
    if (!mounted) return;
    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(content: Text('Error: $e'), backgroundColor: Colors.red),
    );
  }
}""")
para("Method updatePost() memanfaatkan HTTP method PUT untuk memperbarui data yang sudah ada. Sesuai spesifikasi modul praktikum, URL diarahkan ke /posts/1 untuk menyesuaikan batas demo JSONPlaceholder. Status code 200 (OK) menandakan pembaruan sukses. Waktu pencatatan awal (createdAt) dipertahankan saat objek Post diperbarui di dalam state.")

sub("d. Operasi Delete (DELETE) ke REST API")
code("""
Future<void> deletePost(int id) async {
  final url = Uri.parse('https://jsonplaceholder.typicode.com/posts/$id');

  try {
    final response = await _client.delete(
      url,
      headers: {'Content-type': 'application/json; charset=UTF-8'},
    );

    if (!mounted) return;

    if (response.statusCode == 200) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Post berhasil dihapus!'), backgroundColor: Colors.green),
      );
      setState(() {
        createdPost = null;
      });
    } else {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Gagal menghapus post'), backgroundColor: Colors.red),
      );
    }
  } catch (e) {
    if (!mounted) return;
    ScaffoldMessenger.of(context).showSnackBar(
      SnackBar(content: Text('Error: $e'), backgroundColor: Colors.red),
    );
  }
}""")
para("Method deletePost() memanggil HTTP DELETE ke URL resource yang ingin dihapus. Ketika status code 200 diterima, variabel state createdPost diatur kembali menjadi null melalui setState(), sehingga antarmuka pengguna otomatis beralih kembali ke tampilan teks petunjuk awal.")

sub("e. Dialog Interaktif dan Validasi Masukan")
code("""
void showAddPostDialog() {
  final titleController = TextEditingController();
  final bodyController = TextEditingController();

  showDialog(
    context: context,
    builder: (context) => AlertDialog(
      title: const Text('Tambah Post'),
      content: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          TextField(controller: titleController, decoration: const InputDecoration(labelText: 'Nama')),
          TextField(controller: bodyController, decoration: const InputDecoration(labelText: 'Pekerjaan')),
        ],
      ),
      actions: [
        TextButton(onPressed: () => Navigator.pop(context), child: const Text('Batal')),
        ElevatedButton(
          onPressed: () {
            final title = titleController.text.trim();
            final body = bodyController.text.trim();
            if (title.isNotEmpty && body.isNotEmpty) {
              createPost(title, body);
              Navigator.pop(context);
            } else {
              ScaffoldMessenger.of(context).showSnackBar(
                const SnackBar(content: Text('Nama dan Pekerjaan harus diisi'), backgroundColor: Colors.red),
              );
            }
          },
          style: ElevatedButton.styleFrom(backgroundColor: Colors.indigo[900]),
          child: const Text('Simpan', style: TextStyle(color: Colors.white)),
        ),
      ],
    ),
  );
}""")
para("Widget AlertDialog digunakan untuk berinteraksi secara modal dengan pengguna. Validasi dilakukan sebelum request dikirim: jika salah satu field kosong, aplikasi membatalkan pengiriman dan langsung menampilkan SnackBar merah peringatan 'Nama dan Pekerjaan harus diisi'.")

heading("13.4. PEMBAHASAN KARAKTERISTIK REST API DAN JSONPLACEHOLDER")
table([
    ["Operasi CRUD", "Metode HTTP", "Endpoint API", "Status Code Sukses", "Fungsi dalam Aplikasi"],
    ["Create", "POST", "/posts", "201 Created", "Mengirim data baru dari dialog, menerima ID baru (101)."],
    ["Read", "Tampilan Card", "Lokal / State", "State Active", "Menyajikan data objek createdPost secara visual."],
    ["Update", "PUT", "/posts/1", "200 OK", "Mengirimkan data hasil edit ke resource demo ID 1."],
    ["Delete", "DELETE", "/posts/$id", "200 OK", "Menghapus resource dari server dan mereset state lokal."],
], widths=[1.1, 1.1, 1.2, 1.3, 1.5])
para("Penting untuk dipahami bahwa JSONPlaceholder adalah REST API publik berbasis mocking. Operasi POST, PUT, dan DELETE memang menghasilkan respons status code sukses yang realistis (201 dan 200), namun data tersebut tidak benar-benar tersimpan secara permanen pada basis data server. Oleh karena itu, konsistensi data selama aplikasi berjalan dikelola melalui variabel state createdPost di memori lokal aplikasi.")

heading("13.5. HASIL DAN SCREENSHOT APLIKASI")
para("Aplikasi flutter_crud_api telah diuji secara lengkap pada delapan kondisi fungsional antarmuka berikut:")

image(os.path.join(base_dir, "screenshot_crud_awal.png"),
      "Gambar 13.1. Tampilan awal aplikasi sebelum ada data: Teks petunjuk dan tombol aksi tambah aktif", width=2.3)

image(os.path.join(base_dir, "screenshot_crud_dialog_tambah.png"),
      "Gambar 13.2. Dialog form tambah post: Masukan teks Nama dan Pekerjaan terisi", width=2.3)

image(os.path.join(base_dir, "screenshot_crud_card_post.png"),
      "Gambar 13.3. Tampilan data hasil Create (POST): Objek tampil dalam Card beserta ID 101 dan stempel waktu WIB", width=2.3)

image(os.path.join(base_dir, "screenshot_crud_dialog_update.png"),
      "Gambar 13.4. Dialog form update post: Formulir edit otomatis terisi nilai data yang sedang aktif", width=2.3)

image(os.path.join(base_dir, "screenshot_crud_card_updated.png"),
      "Gambar 13.5. Tampilan data setelah berhasil diperbarui (PUT): Card memuat nilai baru dan SnackBar hijau muncul", width=2.3)

image(os.path.join(base_dir, "screenshot_crud_dialog_konfirmasi_hapus.png"),
      "Gambar 13.6. Dialog konfirmasi hapus post: Peringatan konfirmasi sebelum eksekusi DELETE dengan tombol Hapus merah", width=2.3)

image(os.path.join(base_dir, "screenshot_crud_deleted.png"),
      "Gambar 13.7. Tampilan setelah data berhasil dihapus (DELETE): Layar kembali bersih dan SnackBar sukses ditampilkan", width=2.3)

image(os.path.join(base_dir, "screenshot_crud_error.png"),
      "Gambar 13.8. Tampilan notifikasi error / validasi: SnackBar merah muncul saat masukan formulir kosong", width=2.3)

doc.add_page_break()
heading("13.6. KESIMPULAN")
for title, desc in [
    ("Implementasi CRUD Menyeluruh",
     "Aplikasi Flutter berhasil menghubungkan seluruh siklus CRUD (Create, Read, Update, Delete) dengan server eksternal memanfaatkan paket http. Pemetaan metode POST, PUT, dan DELETE merefleksikan standar arsitektur REST secara tepat."),
    ("Pengelolaan Asinkron yang Responsif",
     "Mekanisme async dan await memastikan seluruh request jaringan berjalan di background tanpa membekukan (freeze) antarmuka pengguna, serta memudahkan penanganan kesalahan melalui konstruksi try-catch."),
    ("Reaktivitas UI Melalui setState()",
     "Pemanfaatan setState() terbukti efisien untuk memperbarui status antarmuka secara otomatis setiap kali siklus data berubah, baik saat pembuatan baru, perubahan isi, maupun pengosongan data."),
    ("Pengalaman Pengguna (User Experience)",
     "Integrasi dialog modal untuk formulir masukan, dialog konfirmasi sebelum penghapusan data, dan umpan balik SnackBar berwarna (hijau untuk sukses, merah untuk kesalahan/validasi) menghasilkan antarmuka yang ramah pengguna, aman dari penghapusan tidak disengaja, dan mudah dipahami."),
]:
    titled(title, desc, bullet=True)

# Simpan DOCX
docx_path1 = os.path.join(base_dir, "240605110084_Safri Firzan Sururi_Mobile Prak_Modul 13.docx")
docx_path2 = os.path.join(base_dir, "Laporan_Modul_13.docx")
doc.save(docx_path1)
print("Saved:", docx_path1)
doc.save(docx_path2)
print("Saved:", docx_path2)

# Ekspor ke PDF via Word COM
pdf_path1 = os.path.join(base_dir, "240605110084_Safri Firzan Sururi_Mobile Prak_Modul 13.pdf")
pdf_path2 = os.path.join(base_dir, "Laporan_Modul_13.pdf")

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
print("Selesai pembuatan laporan Modul 13!")
