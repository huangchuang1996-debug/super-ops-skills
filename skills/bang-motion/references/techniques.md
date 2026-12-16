# Teknik — resep efek yang sudah teruji

Angka adalah titik awal yang terbukti enak, bukan hukum. Font, warna, konten selalu milik brand user. Yang diputuskan di style brief: sorotan kata, tanda baca, latar per segmen, gerak latar, gaya render, ritme shot. Setiap pilihan harus berbeda dari proyek sebelumnya.

## Daftar isi

1. Tipografi hidup + 1b. Kontras latar
2. Motion blur berarah
3. Kamera: push-through (opsional, termotivasi) + 3b. Ukuran shot
4. Pan 3D menyusur kalimat + 4b. Hierarki transisi + 4c. Menu transisi
5. Light leak transisi
6. Glow yang benar
7. Latar Three.js + 7b. Latar terang & pergantian + 7c. Menu gerak latar + 7d. Menu permukaan latar (termasuk grainy gradient) + 7e. Menu gaya render objek
8. Tile ikon & mockup UI
9. Ketikan / angka hidup yang deterministik
9b. Video sebagai layer footage
10. Jebakan

## 1. Tipografi hidup

Opener A kaku: KAPITAL SEMUA, bobot 800, selalu di tengah, stagger sama, tanpa penekanan. Opener B hidup: sentence case 500, SATU kata kunci per kalimat disorot, tanda baca muncul terpisah, ukuran/arah/posisi bergantian, gelap–terang bergantian.

Peringatan bentuk: pill + bintang di opener B adalah TANDA TANGAN proyek itu, bukan aturan. Aturannya hanya: kalimat punya penekanan. Sorotan kata OPSIONAL (bisa juga redup → penuh, ukuran, jeda, objek di samping kata); bila dipakai, satu bentuk konsisten per video, ornamen dari bentuk brand.

Menu penekanan (satu per video; `tanpa` sah): `tanpa`, `pill`, `under`, `marker`, `box`, `color`, `strike` — rasa dan kecocokan di `techniques-detail/techniques-typography.md` (bersama CSS/markup/JS `inUp`/`inLeft`/`mark`/`popDot`). Urutan: `inUp` → `mark` → `popDot` (hanya bila bertanda baca).

Aturan keras:
1. Sentence case, bobot 500–600. KAPITAL SEMUA + 800 + font lebar hanya untuk SATU adegan penekanan.
2. Sorotan kata opsional, diputuskan di style brief. Bila tidak dipakai, penekanan dari urutan kata, ukuran/bobot, redup → penuh, jeda, atau objek di samping kata. Kalimat datar tanpa penekanan apa pun ditolak.
3. Dua adegan berturut-turut tidak boleh sama dalam ukuran (sm/md/lg/xl), arah masuk (inUp/inLeft), dan posisi (tengah / dekat objek / kiri-atas).
4. Kalimat panjang dipecah dua baris dengan bobot berbeda (500 lalu 600), atau baris kedua pop menyusul sebagai `.txt2`.
5. Judul, klaim, frase pendek DEFAULT TANPA TITIK (terutama ≤ 4 kata / satu baris). `?` hanya pertanyaan sungguhan, titik hanya gaya dua kalimat pendek yang disengaja, `!` sangat jarang. Gaya diputuskan sekali di brief dan konsisten; tanda baca bila dipakai adalah elemen terpisah yang muncul terakhir — jangan menambah titik hanya karena resepnya punya `popDot`.
6. Teks yang menempel pada objek (mockup, kartu) diposisikan di sisinya (`.pos` + left/top), bukan dipaksa ke tengah di atas objek.

## 1b. Kontras: latar tunduk pada teks

Kegagalan: 96 batang cahaya putih ber-bloom aditif lebih terang daripada judulnya → huruf putih kehilangan tepi, latar ramai tanpa kontras. Aturan yang bisa diukur:

- **Kantong teks**: luminance latar ≤ 25 % (gelap) untuk teks putih, atau ≥ 80 % (terang) untuk teks ink. Bila latar ramai, letakkan `.pocket` (radial-gradient gelap 55 % → transparan) di bawah teks, nyalakan bersama teksnya.
- **Elemen latar apa pun**: warna dari palet sisi GELAP, opacity ≤ .35 di dalam kantong, ≤ 40 elemen terang terlihat, ukuran kecil. Bloom threshold ≥ .55, hanya untuk objek.
- **Uji cepat**: potret frame saat judul penuh, ubah ke grayscale; kalau ada bagian latar seterang huruf, latar terlalu ramai. Sembunyikan semua teks — latar harus terasa TENANG.
- **Irama gelap–terang**: selang-seling adegan gelap dan terang — kontras antar adegan lebih kuat daripada efek di dalam adegan.

## 2. Motion blur berarah

`filter: blur()` CSS mengabur ke segala arah → terlihat "tidak fokus". Motion blur AE mengabur SEARAH gerak; `feGaussianBlur` menerima `stdDeviation="x y"` terpisah (mis. `${v} ${v*0.08}` untuk gerak horizontal). Lebarkan kotak filter (x/y −70 %, width/height 240 % — default memotong ekor), tween 30→0 saat masuk, 0→50 saat keluar, pasang filter saat tween mulai dan LEPAS saat selesai (`filter:'none'`) karena elemen berfilter SVG dirasterisasi ulang tiap frame. Kode lengkap di `techniques-detail/techniques-camera.md`.

## 3. Kamera: push-through (opsional, termotivasi)

Salah satu transisi dari menu §4c — jatah ±1 per video, hanya bila ada alasan (§4b), bukan transisi antar semua segmen. Dorong MASUK ke teks yang pergi (`power2.in`), cut, tarik MUNDUR dari teks baru yang lahir oversized (`power3.out`); lompatan scale di titik cut tidak terlihat karena terjadi saat frame tertutup light leak. `transformOrigin` menunjuk POSISI TEKS (tengah untuk hero, ~'50% 22%' untuk teks di atas) — zoom harus menuju subjek. Sinkron dengan kamera WebGL (`camZ`) menambah kedalaman, tapi rig DOM yang membawa perasaan "kamera". Kode `camThrough` di `techniques-detail/techniques-camera.md`.

## 3b. Ukuran shot — kamera ke elemen (supaya tidak statis)

"Zoom in-out" dalam motion graphic berarti pergantian ukuran shot: kamera mendekat ke satu elemen yang sedang bercerita, lalu mundur lagi. Napas kamera beberapa persen (§4b) hampir tidak terlihat — itu lapisan dasar, bukan jawaban bila video terasa statis.

Kosakata shot (skala dari ukuran elemen): **Wide** (seluruh komposisi), **Medium close-up** (elemen utama + konteks, ⅓–½ frame), **Close-up** (satu elemen mengisi sebagian besar frame).

- Fokus = pusat elemen yang sedang bercerita (teks baru, benda tiba, tombol diklik). Kamera menyambut, bukan mengejar. Pola umum: dekat ke A → wide → dekat ke B; dua shot sama berturut-turut terasa datar.
- Dua tempo: perpindahan shot (ringkas) dan push pelan saat menahan (ease sine) supaya hold tidak mati; penutup (logo/CTA) tetap diberi push pelan. Di cut kamera boleh langsung close-up; video boleh dibuka dalam close-up. Hindari bolak-balik lebih cepat daripada pembaca sempat membaca; teks muncul setelah kamera tiba.
- Rig (`shot()`, `cutTo()`, `frameOn`, `applyCam`) di `techniques-detail/techniques-camera.md`. Satu sistem skala per pembungkus — jangan men-tween `scale` `#world` sekaligus memakai `shot()`. Starter explainer: `look()` = shot, `home()` = wide. Dunia harus lebih luas dari frame (overscan).
- Elemen dunia ikut zoom; label/caption/UI di lapisan layar (HUD) di luar rig. Periksa di puncak tiap shot (teks tidak terpotong, tepi dunia tidak tersingkap); raster cukup tajam untuk skala close-up.

## 4. Pan 3D menyusur kalimat

Untuk 1 (maks 2) segmen istimewa: satu kalimat LEBIH LEBAR dari frame, kamera menyusurinya, tiap kata bangun saat dilewati (xPercent −6 → −94, `rotateY` 10 → −10, kata redup ~20 % di depan kamera, terang setelah dilewati; `rotateY` berayun supaya terasa dolly melengkung; WebGL `camX` ikut geser untuk paralaks). Kode di `techniques-detail/techniques-camera.md`.

## 4b. Transisi antar adegan — hierarki yang benar

Murahan: whip translasi (gap hitam = "pindah halaman") dan spin/yaw/roll kejut (bahasa preset editor). Urutan yang benar:

1. **Kamera bernapas** (fondasi, selalu aktif): drift zoom pelan `sine.inOut` ±4–5 % per adegan, arah bergantian, tanpa lompatan. Tidak pernah diam, tidak pernah menyentak. Hanya lapisan dasar.
2. **Koreografi elemen beririsan**: elemen lama keluar cepat (`power2.in`, blur berarah) SAMBIL elemen baru masuk — irisan waktunya yang membuat perpindahan hidup.
3. **Object wipe**: ornamen menyapu dekat lensa, menutup frame tepat di cut (z ≈ camZ − 3, scale ~2× tinggi frame, diagonal ~1 dtk, puncak skala di cut, arah bergantian). Waspada tween lama yang menulis properti ornamen sama — membunuh wipe.
4. **Zoom termotivasi**: push-through hanya bila ada alasan (menyelam ke layar mockup, masuk lubang logo). Zoom ke area UI yang sedang diklik adalah bahasa demo, bukan efek kejut, dan tidak dihitung jatah (§8).

Element-driven exit tetap bagus: elemen lama terbang MELEWATI lensa (scale ~2.2 + blur + stagger), kamera hanya menyusul halus.

## 4c. Menu transisi — bukan balok persegi yang menyapu

Kegagalan umum: balok warna datar raksasa melintas miring — terasa aneh dan murah. Opener yang berhasil memakai kedalaman: push-through 3D, kartu kaca berputar masuk, tile `rotateY` dari kedalaman, elemen berketebalan melewati lensa. Menu 9 jenis (push-through 3D; kartu berputar; objek berketebalan; sapuan cahaya; mask reveal brand; whip + blur; rack focus; koreografi beririsan; ganti latar di balik cut) di `techniques-detail/techniques-transitions.md`.

Aturan: minimal DUA jenis per video, minimal SATU berkedalaman, wipe ≤ 2. Ditolak: balok datar menyapu penuh frame, garis tipis, satu jenis di semua cut. Wipe hanya bila objek bermakna dan berkedalaman. Transisi tanpa cut yang dibawa objek di `opener-konsep.md`. Medan warna yang MENJADI latar babak berikutnya (logo berbalik warna) boleh maks. dua kali.

## 5. Light leak transisi

Bukan garis cahaya menyapu (murahan), tapi bola cahaya lembut merembes dari tepi, bergantian kiri/kanan: div bulat ±2400px, radial-gradient inti terang → transparan, `blur(64px)`, `mix-blend-mode:screen`, di lapisan PALING ATAS (di atas vignette — cahaya di depan lensa), masuk `sine.in` 40 % durasi → keluar `sine.out` 60 %, drift diagonal pelan, warna aksen brand. Detail di `techniques-detail/techniques-transitions.md`.

## 6. Glow yang benar

Glow di semua judul = teks kusam dan norak. Judul: putih penuh + `text-shadow: 0 4px 28px rgba(0,0,0,.5)` saja (drop shadow keterbacaan, bukan glow). Glow disimpan untuk OBJEK produk: tile/kartu (rim terang + inner glow naik dari bawah), mockup, ornamen, bar spektrum. Elemen realistis (baris app store, tombol) TANPA glow — makin realistis, makin salah glow-nya. Bloom WebGL: `threshold ≥ 0.5`; threshold rendah membuat latar ikut mekar dan seluruh frame putih (sudah pernah terjadi).

## 7. Latar Three.js

Lapisan dari belakang ke depan, diikat `state`: **Nebula** — plane fbm-noise, `NormalBlending` (JANGAN additive), horizon menyala, atas diredupkan ~70 %. **Debu** — 1000–1500 `Points`, ukuran ∝ 1/z. **Grid lantai** — fade JAUH sebelum horizon, opasitas 0.2–0.6. **Ornamen 3D** — `ExtrudeGeometry` + bevel, `MeshStandardMaterial` + DirectionalLight; goyang Y sinus ±0.55 rad, JANGAN putar penuh; satu ornamen "hero" melintas saat transisi. **Tunnel/rush** — partikel PENDEK len 0.8–2.5, ≤300, opacity ≤0.6. **Bloom** — `UnrealBloomPass` strength .75–.95, threshold .52. **Kamera WebGL** — dolly `camZ` + sway sinus + shake beat. Detail di `techniques-detail/techniques-backgrounds.md`.

## 7b. Latar terang & pergantian latar antar adegan

Latar gelap §7 hanya satu bahasa. Opener yang diterima berganti latar mengikuti segmen: gelap untuk masalah → terang untuk solusi → gelap untuk penekanan → blok warna untuk CTA. Itu CONTOH, bukan templat: terang bisa gradien lembut dua warna palet, pastel flat + blob, blok warna solid, kertas bertekstur, atau foto + gradasi. Resep `.paper` + blob + `.line.ink` dan kode pergantian di balik cut/wipe ada di `techniques-detail/techniques-backgrounds.md`.

Berganti bila direncanakan di brief: mood/topik berubah, ritme warna brand, atau aksi di layar (toggle, benda menutup lensa). Bumper satu mood boleh satu warna, tetapi latar tetap BERGERAK (§7c). Tidak sah: latar tak pernah dipertimbangkan dan pergantian tanpa pemicu. Berganti di balik cut/wipe atau sebagai akibat aksi — tidak pernah cross-fade tanpa sebab; teks ganti `.ink`, vignette 0,3–0,4, bloom dimatikan.

## 7c. Menu gerak latar — "gerak tiap detik" bukan berarti benda melintas

Kegagalan umum: opener produk berbeda sama-sama memakai batang cahaya melesat ke samping, karena aturan "gerak harus ada di dunia tiap detik" dibaca sempit — model memilih cara termurah lalu mencari alasannya dari produk. Gerak latar dipilih di style brief dari menu 12 bahasa (latar bertekstur + gerak halus; gradien besar berpindah; blob mengambang; grain hidup dari `t`; sapuan cahaya sekali per segmen; bentuk geometris besar berputar; partikel naik; grid bernapas; teks hantu raksasa; foto Ken Burns + parallax; aliran horizontal hanya untuk tema kecepatan/aliran; medan warna bergantian), berbeda dari proyek sebelumnya. Tabel lengkap di `techniques-detail/techniques-backgrounds.md`.

Aturan: satu bahasa per opener (dua bila latar berganti antar segmen), ditulis di brief sebagai "gerak latar", terpisah dari "tanda tangan gerak" (objek/teks). Menu ini juga berlaku untuk WebGL §7: nebula berdrift + kamera bernapas = #1, debu naik = #7, tunnel/rush = #11. Latar tidak pernah diam di adegan mana pun; pergantian warna (§7b) boleh ditambahkan di atas bahasa gerak mana pun.

## 7d. Menu permukaan latar — gradien, cahaya, tekstur (jangan flat)

"Gelap ≤ 25 % / terang ≥ 80 % di bawah teks" adalah aturan KANTONG TEKS, bukan perintah membuat seluruh latar flat satu warna. Menu permukaan (a) glow horizon, (b) duotone diagonal, (c) mesh terang blob, (d) spotlight + tint, (e) langit berlapis, (f) tekstur + tint (feTurbulence, multiply/overlay .1–.3), (g) grainy gradient — resep CSS lengkap di `techniques-detail/techniques-backgrounds.md`.

Flat satu warna hanya untuk "poster color-block" (dengan grain) dan "flat pop berfoto". Setiap latar ≥ 2 lapis; warna dari palet tema, bukan hitam/putih murni.

**Grainy gradient**: gradien jenuh lembut + butiran halus merata (rasa cetak/analog + dither penangkal banding). Gradien DI BENTUK (lingkaran, lengkung, lubang, kelopak — tepi tajam, isi lembut); palet 2–3 warna berjauhan; butiran monokrom halus di seluruh frame, intensitas sama di terang/gelap; gerak tenang. Resep: `feTurbulence` baseFrequency .8, lapisan `.grain` teratas, butiran melompat 12×/dtk dari `t` (bukan random); WebGL cukup hash di fragment shader. Encode `-crf 10–12 -tune grain`, periksa MP4-nya — unggah ulang resolusi rendah menghilangkan butiran dan memperlihatkan banding. Kulit, bukan kerangka: konsep/transisi tetap dari `opener-konsep.md`.

## 7e. Menu gaya render objek — satu keluarga per video

Satu keluarga per video (dua hanya bila pergantiannya dijadikan momen). Menu: flat solid; flat + titik warna; soft 3D/clay; glossy 3D; kaca/bola bercahaya; isometrik; logam/marmer realistis; garis neon; ilustrasi karakter flat — tabel lengkap di `techniques-detail/techniques-backgrounds.md`. Objek realistis paling efisien dari generator/render 3D sebagai lapisan yang dianimasikan — jangan memaksa Three.js bila hasilnya jauh di bawah. Ditulis di brief, berbeda dari proyek sebelumnya.

## 8. Tile ikon & mockup UI

**Tile ikon** (SATU opsi, bukan default; jumlah mengikuti fitur): rounded-square ±210px, rim aksen 2px, inner glow dari bawah, ikon stroke putih 3.5–4.5, label 1–2 kata; masuk `back.out(1.9)` stagger 0.15.

**Mockup UI**: bezel besar + layar `overflow:hidden`; isi memakai FONT & WARNA PRODUK ASLI; elemen hidup digerakkan dari sumber data yang sama dengan latar 3D; masuk sebagai OBJEK (naik dari bawah, rotateY ±10–24°), bukan kolom layout. Panduan animasi UI app/SaaS di `opener-konsep.md`.

**Kamera mengikuti interaksi UI**: UI penuh + hanya kursor bergerak = rekaman layar diam. Bila klik penting: (1) dekati sebelum klik (zoom 1,4–2,2, 0,6–0,9 dtk, target sedikit di atas tengah); (2) klik terbaca (kursor berhenti ±0,2 dtk, tombol tertekan .92 → 1, kamera nyaris diam); (3) ikuti hasilnya (mundur/geser 0,7–1 dtk, tidak melompat); (4) pilih 1–3 klik penting per babak; hindari zoom bolak-balik < ±1,5 dtk. Kode di `techniques-detail/techniques-camera.md`.

## 9. Ketikan & angka hidup (deterministik)

Ketikan hanya untuk teks yang memang diketik di dunia konsep (pesan, perintah, pencarian inti produk) — bukan kotak input di setiap opener. Ketikan via tween nilai `i` 0→n dengan `onUpdate` slice teks — BUKAN setInterval. Uptime/counter: `f(t) = base + (t − tStart)`, format di render loop. Sparkline/spektrum: jumlah sinus berbeda frekuensi atas `t` — murah, organik, reproducible.

## 9b. Video sebagai layer footage

Motion graphic bisa memakai klip video sebagai layer seperti footage di After Effects — dipotong, diposisikan, di-mask, di-grade, dianimasikan bersama elemen lain. Semua starter membawa helper `clip()`.

Video lebih kuat dari gambar bila: gerak nyata adalah bukti (rekaman layar produk, orang memakai produk, proses berjalan, suasana tempat); satu momen penekanan 3–8 dtk — bukan pengganti seluruh motion design (teks, angka, anotasi, transisi tetap hidup di atasnya). Bila gambar diam cukup menjelaskan, pakai gambar (lebih ringan, ekspor lebih cepat).

Sumber (ditanyakan ke user, seperti foto): file user prioritas; generate via MCP Higgsfield bila disetujui (cek biaya dulu — klip jauh lebih mahal dari gambar); stok berlisensi. Konteks faktual: klip generate dilabeli "ilustrasi/rekonstruksi", bukan rekaman asli; wajah orang nyata tidak di-generate.

Format: MP4 H.264 (`yuv420p`, `+faststart`) atau WebM VP9, tanpa suara, 720p–1080p, potong ke bagian yang dipakai. Deliverable = `index.html` + `assets/`; sebutkan itu ke user. ffmpeg dan helper `clip()` di `techniques-detail/techniques-ui-video.md`.

Pola pemakaian (animasikan PEMBUNGKUS, bukan `<video>`-nya): di dalam perangkat; di dalam wadah (kartu, bingkai, lingkaran, huruf raksasa); belahan layar; layar penuh dengan grade palet + teks di kantong kontras; `in/out`, `rate`, `hold` untuk freeze frame.

Video mengikuti jam timeline (koreksi bila selisih > 0,2 dtk; seek tepat saat scrub/pause). JANGAN `autoplay`/`loop`, jangan panggil `play()` sendiri. `OPENER.seekFrame(t)` men-seek DAN menunggu frame klip siap; `snap.mjs`/`export-frames.mjs` memakainya otomatis. Sembunyikan pembungkus di luar rentang klip. Maks. 2–3 klip tampil bersamaan. Periksa dengan `snap.mjs` di detik yang ada klipnya, bukan hanya di browser.

## 10. Jebakan

Tabel lengkap di `techniques-detail/techniques-traps.md`. Yang paling sering: frame putih (threshold ≥ .5, NormalBlending); elemen muncul mendahului animasi (jangan tulis opacity di selector spesifik); huruf/pill "flash" (state awal `opacity:0` DI CSS); teks patah saat split (tunggu `document.fonts.ready`); angka membuat kartu bergetar (`tabular-nums` + `min-width`); scrub tidak sinkron (sediakan `OPENER.seek(t)`); gambar scrub beda-beda (semua nilai diturunkan dari `t`, tanpa random).

## Detail Files

- `techniques-detail/techniques-typography.md` — CSS/markup/JS tipografi lengkap (§1), menu penekanan, aturan kontras (§1b). Buka saat menulis kode tipografi.
- `techniques-detail/techniques-camera.md` — kode motion blur (§2), `camThrough` (§3), rig ukuran shot (§3b), pan 3D (§4), `camTo`/`camWide` kamera UI (§8). Buka saat menulis rig kamera.
- `techniques-detail/techniques-transitions.md` — hierarki transisi (§4b), menu 9 transisi (§4c), light leak (§5). Buka saat memilih transisi.
- `techniques-detail/techniques-backgrounds.md` — lapisan Three.js (§7), resep latar terang (§7b), tabel gerak latar (§7c), menu permukaan + resep grainy gradient (§7d), tabel gaya render (§7e). Buka saat membangun latar.
- `techniques-detail/techniques-ui-video.md` — tile/mockup (§8), ketikan & angka hidup (§9), video sebagai footage: format, ffmpeg, helper `clip()` (§9b). Buka saat membangun UI atau klip.
- `techniques-detail/techniques-traps.md` — tabel jebakan gejala/sebab/obat (§10). Buka saat hasil render tidak sesuai harapan.
