# Foto dalam opener — detail untuk opener-konsep.md

## Foto dalam opener — sumber aset, persiapan, animasi

Opener tidak harus ikon atau ilustrasi: foto orang, tempat, dan produk nyata membuat brand
terasa dekat (konsep 17; juga cocok untuk 3, 4, 6, 9, 13). Skill tidak boleh mengarang
foto yang sah, jadi sumbernya diputuskan BERSAMA user sebelum membangun.

**1. Tanyakan sumber foto dulu** (satu pertanyaan, sebelum style brief final)
- **Foto dari user** (prioritas): foto brand, duta, pengguna, tempat usaha, atau produk.
  Pastikan user berhak memakainya dan orang di foto setuju tampil.
- **Generate lewat MCP Higgsfield** bila user tidak punya foto dan menyetujuinya.
- **Stok berlisensi** yang disediakan atau disetujui user.
- Tanpa foto: pilih konsep lain atau gaya render ilustrasi (`techniques.md` §7e) — jangan
  diam-diam mengganti foto dengan ilustrasi yang tidak disepakati.

**2. Daftar shot** — tulis di style brief sebelum meminta atau men-generate foto: tiap
babak butuh foto apa (orang pop dari bawah, bersorak, menunjuk ke samping, memegang
ponsel, tangan memegang produk, lokasi pakai, merchandise), orientasi, dan ruang kosong
untuk teks. User yang memberi foto sendiri juga dibantu daftar ini.

**3. Generate via MCP (bila disetujui)**
- `generate_image` dengan satu blok gaya untuk semua shot: foto studio, pencahayaan yang
  sama, latar polos yang kontras dengan baju dan rambut, framing (full body / setengah
  badan), pose, ekspresi. Latar polos memudahkan potongan.
- Konsistensi orang: satu persona per peran; pakai gambar referensi/karakter yang sama
  untuk semua pose supaya wajah dan pakaian tidak berubah antar babak.
- Wajah fiktif — jangan meniru orang nyata, selebriti, atau karyawan brand tanpa izin.
  Busana boleh berwarna brand; logo dan teks brand ditambahkan di kode (stiker/lapisan),
  bukan di-generate, karena teks buatan generator sering rusak.
- Generate satu batch per gaya, lalu tunjukkan hasilnya ke user sebelum dianimasikan.
- `remove_background` → PNG transparan. Bila subjek ikut terhapus atau tepi rambut rusak,
  generate ulang dengan latar lebih kontras — jangan dipaksa.
- Foto lokasi/tempat pakai: foto dokumenter sudut mata, tanpa teks dan merek; penanda
  brand ditempel di kode.

**4. Persiapan foto** (dari user maupun hasil generate)
- Resolusi ≥ 1,5–2× ukuran tampil terbesar — zoom dan push kamera butuh cadangan piksel.
- Pangkas margin transparan (bbox alpha) supaya ukuran CSS = isi; periksa halo putih di
  tepi potongan pada perbesaran 200 %.
- Samakan rasa warna antar foto dengan satu grade tipis yang sama (mis. `filter:
  saturate() contrast()` atau tint palet `soft-light` beropasitas rendah) supaya foto dari
  sumber berbeda terasa satu kampanye.
- Bayangan kontak lembut untuk orang yang "berdiri" di latar; tanpa bayangan untuk orang
  yang terpotong tepi bawah.

**5. Menganimasikan foto supaya tidak diam**
- Orang pop dari bawah dengan overshoot (`back.out`) dan rotasi kecil −4° → 0°, lalu drift
  halus (scale 1 → 1,02) selama ditahan.
- Parallax 2–3 lapis: bentuk flat di belakang, orang di tengah, stiker/pil di depan; kamera
  bergeser dan tiap lapis bergerak dengan kecepatan berbeda.
- Wadah memotong foto: foto dimask blob/bingkai membulat yang mekar. Orang boleh keluar
  bingkai (kepala/tangan melewati tepi) dengan dua salinan: satu dimask wadah, satu
  potongan bagian atas tanpa mask.
- Menembus huruf/bentuk brand: bentuk utuh di belakang orang dan salinan bentuk di depan
  yang dimask sebagian, sehingga orang tampak berpose menembus bentuk.
- Montase di ketukan: posisi dan skala orang tetap, fotonya berganti tiap 0,3–0,8 dtk.
- Ken Burns saja tetap ditolak (SKILL.md larangan struktural); foto latar penuh memakai
  parallax atau kamera yang benar-benar bergerak.

**6. Video sebagai pelengkap** — sumber ditanyakan dengan cara yang sama (file user, generate
lewat MCP dengan cek biaya, atau stok). Contoh di opener: rekaman layar produk di dalam mockup
perangkat pada promo SaaS, B-roll orang memakai produk di dalam wadah bentuk, satu klip
penekanan di antara adegan animasi. Klip dipasang sebagai layer footage yang terikat timeline
(`techniques.md` §9b), bukan video yang diputar sendiri.
