# Animasi UI untuk app & SaaS — detail untuk opener-konsep.md

## Animasi UI untuk app & SaaS — layout, warna, ritme


Untuk produk aplikasi atau SaaS, bukti paling meyakinkan adalah produknya BEKERJA. Apa
pun konsep induknya (5, 9, 10, 15, 16…), opener app/SaaS punya minimal satu babak UI
hidup: UI dirakit, dipakai, dan menghasilkan sesuatu — bukan screenshot diam yang
di-zoom. Konsep 16 menjadikan animasi UI tulang punggung seluruh video.

**Yang wajib hanya itu.** Semua isi bagian ini — kursor, avatar, lencana, karusel,
perangkat, angka layout dan proporsi warna — adalah perbendaharaan, bukan resep. Pilih
yang cocok dengan produk; palet, latar, dan gaya tetap diturunkan dari brand (Hukum #3).

**Membangun UI untuk animasi**
- Susun ulang UI produk user sebagai komponen DOM/vektor yang disederhanakan, bukan
  tangkapan layar: judul, tombol, dan label yang diceritakan tetap terbaca; teks kecil
  lain menjadi garis abu membulat.
- Komponen, warna, istilah, dan font diambil dari produk user sendiri (font UI = font
  produk). Bila user belum punya UI, rancang UI minimal yang masuk akal untuk
  kategorinya dan tunjukkan dulu bersama style brief.
- Satu layar = satu tugas: satu panel, satu aksi, satu hasil. Bagian yang tidak dipakai
  di-crop keluar frame atau diburamkan.
- Panel mengambang tanpa bingkai perangkat: kartu putih, sudut membulat, bayangan lembut
  lebar yang jatuh jauh di bawah (bukan garis tepi). Perangkat (laptop/ponsel) disimpan
  untuk babak pernyataan dan penutup.
- Pemicu aksi bebas dipilih: kursor biasa, jari/tap untuk app ponsel, atau tanpa kursor
  sama sekali (UI bereaksi sendiri). Salah satu variasi OPSIONAL: kursor persona — panah
  kursor dengan avatar bulat pengguna di sampingnya, dipakai bila penting menunjukkan
  SIAPA yang bekerja (avatar dari user atau dibuat baru).
- Data selalu hidup: bar mengisi berurutan, progres bertingkat, angka berjalan, baris
  daftar muncul stagger (deterministik, `techniques.md` §9).
- Kamera ikut interaksi bila perlu: sebelum klik penting kamera mendekat ke area target,
  klik terbaca besar, lalu mundur/geser ke hasilnya (`techniques.md` §8). Tidak di setiap
  klik — babak UI yang tenang boleh lebar saja, asal video tidak terasa statis.

**Contoh urutan — konsep 16** (bukan naskah — Hukum kerangka #7; alur diambil dari produk user)
1. Alat lama berserakan: jendela dan berkas melayang di bidang miring 3D, kamera drift.
2. Ikon produk lahir dari balik tumpukan: simbol berputar sendirian, lalu wadah ikon
   aplikasi tumbuh di belakangnya.
3. Ikon naik mengecil; judul muncul; UI dirakit (input, chip saran); pemicu aksi (kursor,
   jari, atau UI sendiri) menjalankannya.
4. Panel mekar ke langkah berikut: unggah/pilih → proses dengan progres.
5. Hasil: dokumen/dashboard dengan data yang mengisi; kamera geser pelan.
6. Hasil dikunci ke lencana yang menyusut sampai tinggal ikon; lencana integrasi menempel.
7. Siapa yang memakai: avatar peran + pil label pop tersebar.
8. Ekosistem: jendela dan ikon berkas pop, lalu melengkung menjadi karusel di sekitar ikon.
9. Isi berganti, wadah tetap: satu dokumen, judul kasus pakai berganti 3–5 kali.
10. Kalimat manfaat + baris chip kemampuan yang berjalan.
11. Sisi ikon 3D raksasa lewat sebagai medan warna → ikon mundur → letupan & orbit
    integrasi.
12. Pernyataan posisi di samping ikon; perangkat masuk mendorong kalimat, ikon terbang ke
    layarnya, jendela UI keluar dari layar.
13. Babak masalah (opsional): satu benda simbol gelap besar + kalimat masalah.
14. Penutup: perangkat di atas alas berputar pelan dengan UI asli, ikon + kalimat ajakan
    kata per kata di sisinya; ikon membesar ke lensa sebagai bumper.

**Menu gerak UI** (pilih yang dituntut alur produk; jangan semua)
- **Perakitan komponen**: judul → bar input mekar dari tengah → placeholder diketik →
  baris chip saran menyusul stagger dari bawah.
- **Klik yang terasa**: kursor tiba dengan ease-out, berhenti ±0,2 dtk, tombol tertekan
  (scale .92 → 1), baru layar bereaksi; bila klik itu penting, kamera mendekat sebelum
  klik dan mundur/geser sesudahnya.
- **Panel mekar ke langkah berikut**: panel yang diklik membesar dan isinya berganti
  menjadi layar langkah berikutnya — satu wadah, bukan ganti slide.
- **Berkas terbang ke dropzone**: thumbnail berkas dibawa kursor ke area unggah; begitu
  jatuh, baris progres analisis mengisi satu per satu.
- **Grafik mengisi berurutan**: bar horizontal tumbuh dari kiri dengan stagger ±0,08 dtk;
  warna data bergradasi dari warna brand ke warna kedua.
- **Jendela melayang miring 3D**: jendela UI dan kartu tabel pada bidang miring
  (rotateX 20–35°, rotateZ −10…−20°); ikon jenis berkas/integrasi menempel di sudutnya.
- **Karusel jendela**: jendela melengkung membentuk silinder yang berputar mengelilingi
  ikon produk; ikon flip di tengah.
- **Isi berganti, wadah tetap**: satu panel diam; judul di atasnya berganti dengan roll
  vertikal (lama naik memudar, baru naik dari bawah) dan glyph ikonnya flip — tiap
  ±1,5 dtk. Banyak kasus pakai tanpa menjejer kartu.
- **Chip berjalan**: 2–3 baris chip kemampuan/template bergeser horizontal pelan, arah
  bergantian per baris; tiap chip punya garis aksen warna di tepi kiri.
- **Peran pop + pil label**: avatar bulat pop satu per satu di posisi tersebar asimetris;
  dari tiap avatar garis tipis terbentang lalu menjadi pil label peran.
- **Lencana integrasi**: produk dan layanan terhubung masing-masing di lencana bulat
  putih; lencana kedua mekar dari titik lalu menempel di samping yang pertama.
- **Letupan & orbit integrasi**: ikon layanan meletup keluar dari ikon produk, melayang
  tersebar, lalu tersedot kembali.
- **Ikon app 3D tebal**: ikon produk punya ketebalan sisi yang terlihat saat berputar;
  dipakai sebagai pemisah bab dan bumper penutup.
- **Perangkat membawa UI**: perangkat masuk dari tepi mendorong kalimat keluar; ikon flip
  dan terbang ke layarnya; jendela UI keluar dari layar dan melayang di sekitarnya.
- **Kartu diangkat keluar**: UI meredup ke abu, satu widget terangkat melayang di depan,
  latar di belakangnya berubah menjadi medan warna brand.
- **UI meledak menjadi diagram**: kolom satu bagian terlepas menjadi kartu yang terhubung
  garis induk → anak.
- **Fokus kedalaman**: satu kartu membesar tajam, kartu lain mengecil dan buram.
- **Layar terbelah UI / klaim**: belahan terang berisi potongan UI, belahan warna berisi
  klaim; belahan menutup menjadi zoom ke detail berikutnya.

**Layout** (angka titik tolak, bukan target)
- Contoh: latar satu bidang abu sangat terang hampir di semua babak dan kartu UI putih
  murni yang terangkat hanya oleh bayangan. Latar gelap, berwarna brand, atau bergradien
  sama sahnya bila brand memintanya; latar tetap bergerak (§7c) dan boleh berganti warna
  per bab.
- Satu objek fokus per momen: ikon produk ±15–27 % tinggi frame, panel UI demo 60–90 %
  lebar frame, perangkat ±45–55 % lebar.
- Teks satu gaya: grotesk geometris bobot regular, sentence case, hampir hitam; tinggi
  baris ±6 % tinggi frame, 1–2 baris. Teks tidak ditumpuk di atas UI — ia berdiri di SISI
  objek (kiri ikon/perangkat, atau di atas panel sebagai judul); ikon produk boleh menjadi
  "kata terakhir" kalimat.
- Chip dan tombol yang merupakan bagian UI boleh banyak; itu antarmuka, bukan badge
  dekoratif.

**Warna** (proporsi titik tolak; warnanya dari brand)
- Contoh: ±86 % luas layar putih/abu sangat terang, ±7 % abu sedang (garis teks UI, bayangan),
  ±2 % gelap (teks), ±4 % warna brand (ikon, tombol, pil, bar). Warna lain hanya dari
  data (gradien grafik) dan ikon integrasi.
- Warna brand memenuhi layar hanya sekali atau dua kali, sebagai permukaan ikon 3D
  raksasa yang lewat di depan kamera — itulah penanda bab.
- Satu benda gelap besar boleh muncul sekali di babak masalah supaya kontras emosinya
  terasa.

**Ritme**
- 50–60 dtk, 12–16 babak 2–6 dtk; musik kontinu tanpa VO — semua terbaca tanpa suara.
- Hampir semua perpindahan dibawa UI (menu transisi di bawah); cut keras paling banyak
  dua, masing-masing menandai bab.
- Kalimat muncul kata per kata dari abu muda/buram ke gelap tajam (±0,12–0,2 dtk per
  kata); saat kalimat berganti, kata baru masuk sementara kata lama memudar dan baris
  ikut bergeser.
- Tanpa kata sorotan: penekanan datang dari ikon di samping kalimat, urutan kata, dan jeda.

**Jaga-jaga**
- Logo layanan pihak ketiga hanya bila produk user memang terintegrasi dan user setuju
  menampilkannya; selain itu pakai ikon jenis berkas generik (dokumen, tabel, surat,
  grafik).
- Istilah, kalimat, nama template, dan data diambil dari produk user — jangan menyalin isi
  UI referensi.
- Screenshot asli boleh sebagai isi layar perangkat di babak penutup; demo di babak inti
  tetap komponen yang bisa dianimasikan.
