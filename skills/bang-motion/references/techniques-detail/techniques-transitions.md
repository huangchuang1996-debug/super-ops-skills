# Teknik — transisi & light leak (detail)

Hierarki transisi (§4b), menu transisi (§4c), light leak (§5). Buka file ini saat memilih transisi antar adegan.

## Hierarki transisi (§4b)

Dua jenis yang terasa murahan: whip translasi (menyingkap gap hitam, terbaca "pindah halaman"), dan spin/yaw/roll kejut (bahasa preset editor video, bukan motion design). Urutan yang benar:

1. **Kamera bernapas** (fondasi, selalu aktif): rig dunia drift zoom pelan `sine.inOut` ±4–5 % per adegan, arah bergantian, dirantai tanpa lompatan. Kamera tidak pernah diam dan tidak pernah menyentak. Napas ini hanya lapisan dasar — tidak terbaca sebagai "zoom in-out"; untuk itu pakai ukuran shot (§3b).
2. **Koreografi elemen beririsan**: elemen adegan lama keluar (cepat, `power2.in`, blur berarah) SAMBIL elemen adegan baru masuk — irisan waktunya yang membuat perpindahan terasa hidup, bukan efek kameranya.
3. **Object wipe**: ornamen (bintang/bentuk brand) menyapu DEKAT lensa dan menutup frame tepat di titik cut; adegan berganti di baliknya. Posisi z ≈ (camZ − 3), scale dunia ~2× tinggi-frame-pada-jarak-itu, lintasan diagonal `power1.inOut` ~1 detik, puncak skala tepat di cut, arah bergantian antar pemakaian. Awas tween lama yang masih menulis properti ornamen yang sama — ia membunuh wipe (cek overlap waktu).
4. **Zoom termotivasi**: push-through sebagai TRANSISI (jatah ±1 per video) HANYA bila ada alasannya — menyelam ke layar mockup, masuk ke lubang logo. Zoom tanpa motivasi terasa efek kejut. Jatah ini khusus zoom transisi: kamera yang mendekat ke area UI yang sedang diklik lalu mundur lagi adalah bahasa demo, bukan efek kejut, dan tidak dihitung jatah (§8 "Kamera mengikuti interaksi UI").

Element-driven exit tetap resep bagus: elemen lama terbang MELEWATI lensa (scale ~2.2 + blur + stagger), kamera cuma menyusul halus (tanpa lompatan).

## Menu transisi (§4c)

Pilih dari menu ini; dalam satu video minimal DUA jenis, minimal SATU yang berkedalaman (3D/perspektif), dan wipe paling banyak dua kali:

| # | Transisi | Cara | Rasa |
|---|---|---|---|
| 1 | Push-through 3D | `camThrough` + lapisan dengan `translateZ` berbeda (perspective 1400px) sehingga lapisan depan lewat lebih cepat | menyelam ke dunia |
| 2 | Kartu/objek berputar masuk (`rotateY` −35° → 0, `perspective`) | objek berikutnya datang dari kedalaman sambil berputar, yang lama pergi sebaliknya | premium, taktil |
| 3 | Objek melewati lensa dengan KETEBALAN | logo ekstrusi/kartu kaca/tile 3D (bukan persegi datar) membesar 1 → 2,5×, blur berarah, frame tertutup sesaat | sinematik |
| 4 | Sapuan cahaya (light leak / bloom through) | cahaya menutup 40–60 % frame di titik cut, bukan 100 % | lembut |
| 5 | Mask reveal lewat bentuk brand | adegan baru terlihat lewat lubang berbentuk logo/huruf yang membesar (`clip-path`/`mask`) | brand kuat |
| 6 | Whip dengan blur berarah | dunia bergeser 120–200 px + blur 18 px, 0,3 dtk, ke arah yang berganti | energik |
| 7 | Rack focus / kedalaman | adegan lama diblur & diperkecil ke belakang, adegan baru tajam dari depan | naratif |
| 8 | Koreografi beririsan tanpa cut | elemen lama keluar cepat sementara elemen baru sudah masuk; kamera bernapas terus | mengalir |
| 9 | Ganti latar di balik #1–#5 | pergantian gelap↔terang/blok warna terjadi saat frame tertutup | segmen baru |

Ditolak sebagai default: persegi/balok warna datar yang menyapu penuh frame, garis tipis menyapu, dan satu jenis transisi yang diulang di semua cut. Wipe boleh hanya bila objeknya bermakna dan punya kedalaman (kartu kaca, logo ekstrusi, tile), bukan bidang datar.

Transisi tanpa cut yang dibawa objek (benda adegan baru menjadi wipe, keluar dari layar, match cut bentuk + ganti gaya render, tarik mundur menyingkap tujuan, tangan penjemput, menembus simbol, parade mendorong, putar tipis → kartu warna membuka, halaman naik bertumpuk, titik tumbuh, wadah mekar/menyusut, hasil menjauh jadi kalimat, zoom ke potongan UI, meredup lalu berganti, hapus-ketik) ada di `opener-konsep.md` → "Menu transisi yang dibawa benda". Medan warna palet yang MENJADI latar babak berikutnya — logo tetap di tempat dan berbalik warna di garis medan — bukan balok dekoratif yang lewat: boleh, paling banyak dua kali per video.

## Light leak transisi (§5)

Bukan garis cahaya menyapu (terlihat murahan), tapi bola cahaya lembut yang merembes dari tepi, bergantian kiri/kanan:

- div bulat ±2400px, radial-gradient inti terang → transparan, `blur(64px)`, `mix-blend-mode:screen`, **di lapisan PALING ATAS** (di atas vignette; ia cahaya di depan lensa, bukan properti dunia)
- masuk `sine.in` 40 % durasi → keluar `sine.out` 60 %; drift diagonal pelan
- warnai sesuai aksen brand
