# Teknik — latar & permukaan (detail)

Latar Three.js (§7), latar terang (§7b), gerak latar (§7c), permukaan latar dan grainy gradient (§7d), gaya render objek (§7e). Buka file ini saat membangun latar.

## Latar Three.js (§7)

Lapisan dari belakang ke depan, semua diikat `state`:

- **Nebula**: plane fbm-noise shader, `NormalBlending` (JANGAN additive — menumpuk lewat bloom → putih), gradasi vertikal: `exp(-((y-0.02)*3.4)^2)` menyalakan horizon, atas diredupkan ~70 %. Ini penangkal "latar flat".
- **Debu**: 1000–1500 `Points`, ukuran ∝ 1/z, kelip via sinus per-seed.
- **Grid lantai**: shader `fwidth`-antialiased, fade JAUH sebelum horizon (garis yang bertemu di horizon menumpuk jadi pita terang memotong teks); opasitas per adegan 0.2–0.6, jangan lebih.
- **Ornamen 3D** (bintang ✦, bentuk brand): `Shape` + kurva cekung → `ExtrudeGeometry` + bevel, `MeshStandardMaterial` + DirectionalLight — Basic material terlihat flat, dan flat = PPT. Goyangkan sumbu Y dengan sinus ±0.55 rad, JANGAN putar penuh (benda pipih dilihat dari samping = sebatang garis). Satu ornamen "hero" melintas cepat saat transisi.
- **Tunnel/rush**: partikel PENDEK (len 0.8–2.5), warna gelap-sedang, ≤300 buah, opasitas ≤0.6 — versi garis panjang putih terlalu ramai dan membuat teks tidak kontras.
- **Bloom**: `UnrealBloomPass(strength .75–.95, radius .7, threshold .52)`, + denyut kecil mengikuti beat.
- **Kamera WebGL**: dolly `camZ` per adegan + handheld sway sinus lambat + shake beat via sinus frekuensi tinggi.

Gradient tambahan yang murah: div `mix-blend-mode:screen` berisi radial-gradient aksen di bawah-tengah, DI DALAM rig `#world`.

## Latar terang & pergantian latar (§7b)

Latar WebGL gelap di §7 hanya satu bahasa. Salah satu opener yang diterima berganti latar mengikuti segmennya: dasar gelap untuk masalah → terang untuk solusi → kembali gelap untuk penekanan → blok warna untuk CTA. Itu CONTOH, bukan templat: terang bisa gradien lembut dua warna palet, warna pastel flat dengan blob, blok warna solid, kertas bertekstur, atau foto dengan gradasi. Resep versi terang (kertas dan gradien memakai CSS yang sama, cukup ganti `background`):

```css
.paper{position:absolute;inset:0;opacity:0;visibility:hidden;
  background:linear-gradient(180deg,#F7FAFF 0%,#EEF4FF 55%,#E6EEFF 100%)}
.paper .b{position:absolute;border-radius:50%;pointer-events:none}          /* blob warna lembut, ikut palet */
.paper .b1{left:-260px;top:-380px;width:1100px;height:1100px;background:radial-gradient(circle,color-mix(in srgb,var(--accent-lit) 38%,#fff) 0%,transparent 68%)}
.paper .b2{left:1180px;top:520px;width:1000px;height:1000px;background:radial-gradient(circle,color-mix(in srgb,var(--accent) 22%,#fff) 0%,transparent 66%)}
.line.ink{color:#0B1B33;text-shadow:none}                                    /* teks untuk latar terang */
```
```js
/* ganti latar DI BALIK cut/wipe: frame sedang tertutup, lompatan tak terlihat */
tl.set('#paper',{autoAlpha:1},atCut); tl.to('#gl',{opacity:0,duration:.25},atCut);
tl.to('.vignette',{opacity:.35,duration:.4},atCut); tl.to('.bgfx',{opacity:0,duration:.25},atCut);
tl.to('.paper .b',{x:60,y:-40,duration:3,ease:'sine.inOut',yoyo:true,repeat:1,stagger:.4},atCut); // blob hidup
/* di t=0 (loop): kembalikan semuanya */
tl.set('#paper',{autoAlpha:0},0); tl.set(['#gl','.vignette','.bgfx'],{opacity:1},0);
```

Kapan berganti: kapan pun dibutuhkan, direncanakan di style brief — mood atau topik segmen berubah (masalah → solusi, klaim → produk, isi → CTA), brand warna-warni menuntut ritme warna (medan warna palet bergantian), atau aksi di layar mengubahnya (toggle dinyalakan, benda menutup lensa, ikon membesar memenuhi frame). Bumper pendek atau opener satu mood boleh satu warna latar, tetapi latar itu tetap BERGERAK (§7c) — latar diam ditolak. Yang tidak sah: latar yang tidak pernah dipertimbangkan (gelap otomatis karena starter-nya gelap) dan pergantian tanpa pemicu. Bila berganti: di titik cut/ketukan, di balik wipe/benda (camThrough/wipe/leak), atau sebagai akibat aksi di layar — tidak pernah cross-fade tanpa sebab; teks ganti varian (`.ink`) dan kantong gelap (`.pocket`) dimatikan di adegan terang; vignette diringankan (0,3–0,4), bloom WebGL dimatikan. Gradien terang contoh: `background:linear-gradient(160deg,color-mix(in srgb,var(--accent-lit) 30%,#fff),#fff 55%,color-mix(in srgb,var(--accent) 14%,#fff))`.

## Menu gerak latar (§7c)

Gerak latar dipilih di style brief dari menu ini, dan harus berbeda dari proyek sebelumnya:

| # | Bahasa gerak latar | Rasa | Catatan |
|---|---|---|---|
| 1 | Latar bertekstur + kamera bernapas + satu gerak halus (tint/cahaya/grain bergeser pelan) | tenang, mahal | pilihan paling tenang yang masih sah; latar yang benar-benar diam ditolak |
| 2 | Gradien besar yang berpindah/berputar pelan (2–3 warna palet) | lembut, modern | `background-position`/sudut di-tween 8–15 dtk |
| 3 | Blob warna mengambang (2–4 lingkaran blur) | ramah, ringan | ikut palet; drift ±60 px, 4–6 dtk |
| 4 | Grain/tekstur kertas yang hidup (offset mask per frame dari t) | organik, cetak | jangan noise acak — offset dari `t` |
| 5 | Sapuan cahaya SEKALI per segmen (light sweep) | premium | bukan sapuan terus-menerus |
| 6 | Bentuk geometris besar (lingkaran/garis/logo negatif) berputar 20–40 dtk per putaran, 2 lapis parallax | brand, kuat | bentuk dari logo/tema |
| 7 | Partikel NAIK pelan (debu, gelembung, percik) | hangat, hidup | bukan horizontal; opacity ≤ .35 di kantong teks |
| 8 | Grid/pola yang bernapas (skala/opacity 1.0↔1.04, 6–10 dtk) | teknis, presisi | tanpa scroll |
| 9 | Teks hantu raksasa bergeser lambat di belakang | editorial | kontras rendah ≥ .12, satu gaya |
| 10 | Foto/ilustrasi tema dengan Ken Burns + parallax 2 lapis | naratif | butuh gradasi gelap di sisi teks |
| 11 | Aliran horizontal (streak/lane/range/hujan partikel) | kecepatan, data | HANYA bila tema = kecepatan/aliran; sudah dipakai dua proyek berturut → hindari kecuali dengan cara yang jelas baru |
| 12 | Medan warna palet bergantian (sapuan/snap 0,15–0,3 dtk, dipicu benda, aksi UI, atau ketukan) | pop, energik | untuk brand warna-warni; tiap medan diisi bentuk flat/objek yang bergerak |

Aturan: satu bahasa per opener (boleh dua bila latar berganti antar segmen), ditulis di style brief pada baris "gerak latar", terpisah dari "tanda tangan gerak" (yang menggerakkan OBJEK/teks, bukan latar). Menu ini juga berlaku untuk latar WebGL §7: nebula yang berdrift pelan + kamera bernapas adalah #1, debu naik adalah #7; "tunnel/rush" adalah #11. Latar tidak pernah diam di adegan mana pun; pergantian warna latar (§7b) boleh ditambahkan di atas bahasa gerak mana pun.

## Menu permukaan latar (§7d)

"Gelap ≤ 25 % / terang ≥ 80 % di bawah teks" adalah aturan KANTONG TEKS, bukan perintah membuat seluruh latar flat satu warna. Opener yang diterima memakai latar yang kaya. Menu (semua dari token palet; nilai bebas diubah):

```css
/* a. glow horizon (gelap) */ background:radial-gradient(70% 42% at 50% 108%,color-mix(in srgb,var(--accent) 34%,transparent),color-mix(in srgb,var(--accent) 12%,transparent) 48%,transparent 70%),linear-gradient(180deg,#05060a,var(--base) 60%,#0b1020);
/* b. duotone diagonal   */ background:linear-gradient(160deg,color-mix(in srgb,var(--accent) 55%,#000) 0%,var(--base) 45%,color-mix(in srgb,var(--accent-lit) 30%,#000) 100%);
/* c. mesh terang (blob) */ background:#F7FAFF; + 3–4 <i> radial-gradient(circle,color-mix(in srgb,var(--accent-lit) 38%,#fff),transparent 66%) berukuran 800–1200 px, drift ±60 px
/* d. spotlight + tint   */ background:radial-gradient(55% 60% at 50% 40%,color-mix(in srgb,var(--accent) 18%,var(--base)),var(--base) 75%);
/* e. langit berlapis    */ background:linear-gradient(180deg,#cfe0f5 0%,#f5efe3 100%); + pita warna tipis 2–3 lapis dengan opacity .2–.4
/* f. tekstur + tint     */ kertas/grain (feTurbulence) di atas a/b/c dengan mix-blend-mode:multiply/overlay, opacity .1–.3
/* g. grainy gradient    */ gradien jenuh 2–3 warna di BENTUK dan latar + lapisan butiran halus di atas semuanya (resep di bawah)
```

Aturan: flat satu warna hanya untuk arah "poster color-block" (diberi grain/tekstur halus) dan "flat pop berfoto" (medan flat sah karena berganti cepat dan selalu diisi bentuk flat/objek yang bergerak). Setiap latar punya ≥ 2 lapis (dasar + cahaya/tekstur/blob). Warna latar dari palet tema, bukan hitam/putih murni.

### Grainy gradient (gradien berbutir)

Istilah populernya *grainy gradient* atau *noisy gradient*: gradien warna jenuh yang lembut ditambah butiran halus merata. Butiran membuat gradien terasa cetak/analog, dan sekaligus menjadi dither yang mencegah banding (garis tangga) saat video dikompres.

**Ciri gaya**
- Gradien diletakkan DI BENTUK, bukan hanya di latar: lingkaran, lengkung, lubang, kelopak, lapisan konsentris. Tiap bentuk bercahaya dari dalam lalu memudar ke warna dalam/gelap; tepinya tetap tajam, isinya lembut.
- Palet 2–3 warna yang berjauhan (mis. biru ↔ oranye, teal ↔ krem, ungu ↔ merah muda) di atas dasar gelap atau warna dalam.
- Butiran monokrom halus di seluruh frame (latar DAN objek), intensitas sama di terang dan gelap — bukan bintik besar, bukan debu.
- Gerak tenang: lapisan membuka/berputar pelan, kamera menembus lubang bentuk, satu bola cahaya kecil memandu mata.

**Resep**
```html
<svg width="0" height="0" style="position:absolute"><filter id="grain" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="3" stitchTiles="stitch"/>
  <feColorMatrix type="saturate" values="0"/></filter></svg>
<div class="grain" id="grain"></div>   <!-- lapisan teratas, di atas latar dan objek -->
```
```css
.shape{background:radial-gradient(60% 60% at 50% 30%,var(--c-lit),var(--c-mid) 45%,var(--c-deep) 100%)}
.grain{position:absolute;inset:-60px;pointer-events:none;filter:url(#grain);opacity:.22;mix-blend-mode:overlay}
```
```js
/* butiran hidup yang deterministik: posisi melompat 12× per detik dari t, bukan Math.random */
const grainAt=t=>{const k=Math.floor(t*12);grainEl.style.transform=`translate(${k*37%60-30}px,${k*61%60-30}px)`;};
```
- Latar gelap: overlay/soft-light, opacity .15–.3. Latar terang: multiply, opacity .08–.15.
- `baseFrequency` .65–.9 pada 1920×1080 memberi butiran 1–2 px; lebih halus dari itu hilang saat encode.
- WebGL: tambahkan di akhir fragment shader `col += (hash(gl_FragCoord.xy + floor(uTime*12.)) - .5) * .06;` — lebih ringan daripada filter SVG layar penuh.
- Preview real-time berat dengan filter SVG layar penuh: buat sekali tile noise 256 px di canvas lalu pakai sebagai `background-image` berulang. Untuk render per frame keduanya aman.

**Jaga-jaga**
- Butiran dan gradien halus rusak oleh kompresi: encode dengan `-crf 10–12 -tune grain` (libx264) atau bitrate tinggi, lalu periksa MP4-nya — bukan hanya browser. Video yang diunggah ulang di resolusi rendah kehilangan butiran dan memperlihatkan banding; butiran yang sedikit lebih besar lebih tahan.
- Kantong teks tetap diuji kontras; teks kecil boleh diletakkan di atas lapisan grain supaya hurufnya tidak tampak kotor.
- Grainy gradient adalah kulit, bukan kerangka: konsep dan transisi tetap dari `opener-konsep.md`.

## Menu gaya render objek (§7e)

Pilih satu keluarga per video, atau dua bila pergantiannya dijadikan momen (bentuk flat berputar dan ternyata benda 3D). Mencampur tanpa alasan terasa seperti kumpulan aset stok.

| Gaya render | Ciri | Cara di web | Cocok untuk |
|---|---|---|---|
| Flat solid | isi warna rata, tanpa bayangan, bentuk geometris | SVG/CSS | app konsumen, edukasi, infografik |
| Flat + titik warna | lingkaran palet berbagai ukuran tersebar, bergerak elastis di sekitar objek | SVG + GSAP | brand ceria, logo reveal |
| Soft 3D / clay | matte pastel, sudut membulat tebal, bayangan lembut | Three.js `MeshStandardMaterial` roughness .7–.9, atau gambar hasil generator | fintech ramah, edukasi, produktivitas |
| Glossy 3D | plastik mengilap, rim light, pantulan lingkungan | `MeshPhysicalMaterial` clearcoat 1 + envMap | tech, keamanan, gaming |
| Kaca / bola bercahaya | transparan, pembiasan, inti bercahaya | `MeshPhysicalMaterial` transmission 1 + bloom kecil | AI, portal, pemandu mata |
| Isometrik | sudut 30°, tanpa perspektif, blok rapi | transform isometri CSS atau kamera ortografik | properti, SaaS, peta proses |
| Logam/marmer realistis | PBR, kedalaman bidang, gelap sinematik | Three.js PBR + HDRI + DOF, atau render/generator diimpor sebagai lapisan | penghargaan, mewah, event |
| Garis neon di gelap | outline tipis bercahaya, lengkung/bingkai berlapis | SVG stroke + glow tipis, atau garis Three.js | tech, musik, portal |
| Ilustrasi karakter flat | tokoh vektor, warna hangat, tekstur tipis | SVG/PNG berlapis | komunitas, layanan, explainer |

- Objek realistis (logam, marmer, perangkat) paling efisien dibuat sebagai gambar/video dari generator atau render 3D, lalu dianimasikan sebagai lapisan (parallax, masuk/keluar, DOF palsu) — jangan memaksa Three.js bila hasilnya jauh di bawah.
- Gaya render ditulis di style brief dan berbeda dari proyek sebelumnya.
