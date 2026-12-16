# Teknik — kamera & blur (detail)

Motion blur (§2), push-through (§3), rig ukuran shot (§3b), pan 3D (§4), kamera UI (§8). Buka file ini saat menulis rig kamera.

## Motion blur berarah (§2)

`filter: blur()` CSS mengabur ke segala arah → terlihat "tidak fokus". `feGaussianBlur` menerima `stdDeviation="x y"` terpisah:

```js
// buat <filter> sekali per tween, lebarkan kotaknya (default memotong ekor)
f.setAttribute('x','-70%'); f.setAttribute('y','-70%');
f.setAttribute('width','240%'); f.setAttribute('height','240%');
// tween nilai 30→0 saat masuk, 0→50 saat keluar; sumbu ikut arah gerak
blur.setAttribute('stdDeviation', `${v} ${v*0.08}`);   // gerak horizontal
```

Pasang filter saat tween mulai, LEPAS saat selesai (`filter:'none'`) — elemen yang terus memakai filter SVG dirasterisasi ulang tiap frame, mahal.

## Push-through (§3)

Tiga langkah pada rig `#world` (dunia utuh):

```js
const camThrough = (atCut, {push=2.0, from=1.5, inDur=.5, outDur=.95,
                            oOut='50% 50%', oIn='50% 50%'} = {}) => {
  tl.set(rig, {transformOrigin:oOut}, atCut-inDur);
  tl.to (rig, {scale:push, duration:inDur, ease:'power2.in'}, atCut-inDur);
  tl.set(rig, {transformOrigin:oIn, scale:from}, atCut);
  tl.to (rig, {scale:1, duration:outDur, ease:'power3.out'}, atCut);
};
```

- Dorong MASUK ke teks yang pergi (`power2.in`), cut, tarik MUNDUR dari teks baru yang lahir oversized (`power3.out`).
- Lompatan scale di titik cut tidak terlihat karena terjadi saat frame kosong / tertutup light leak.
- `transformOrigin` menunjuk POSISI TEKS (tengah untuk hero; ~'50% 22%' untuk teks di atas) — zoom harus menuju subjek.
- Sinkron dengan kamera WebGL (`camZ`) menambah kedalaman, tapi rig DOM yang membawa perasaan "kamera".

## Rig ukuran shot (§3b)

```js
const CAM = {s:1, fx:W/2, fy:H/2};                       // skala + titik fokus (koordinat dunia)
const shot  = (at, dur, s, fx, fy, ease='power2.inOut') => tl.to(CAM, {s, fx, fy, duration:dur, ease}, at);
const cutTo = (at, s, fx, fy) => tl.set(CAM, {s, fx, fy}, at);   // lompat di titik cut
// ukuran dari elemen: fill ≈ bagian frame yang diisi target (close-up besar, medium close-up sedang)
const rectIn = (el, root) => { let x = 0, y = 0, n = el;
  while (n && n !== root) { x += n.offsetLeft; y += n.offsetTop; n = n.offsetParent; }
  return {x, y, w: el.offsetWidth, h: el.offsetHeight}; };          // elemen SVG: pakai getBBox()
const frameOn = (el, fill) => { const r = rectIn(el, world);
  return [Math.max(1, Math.min(W * fill / r.w, H * fill / r.h)), r.x + r.w / 2, r.y + r.h / 2]; };
// di render(t):
function applyCam(t){
  const s = CAM.s * (1 + .01 * Math.sin(t * .7));                  // napas halus di atas shot (opsional)
  let tx = W/2 - CAM.fx * s, ty = H/2 - CAM.fy * s;
  tx = Math.min(0, Math.max(W - W * s, tx)); ty = Math.min(0, Math.max(H - H * s, ty));   // tepi dunia tak tersingkap
  world.style.transform = `translate(${tx}px,${ty}px) scale(${s})`; }
// contoh: shot(T, .8, ...frameOn($('#judul'), .6)); shot(T + 2, .7, 1, W/2, H/2);
```

- Satu sistem skala per pembungkus: bila adegan memakai `shot()`, jangan sekaligus men-tween `scale` pada `#world` dari `breathe()`/push-through; tumpuk napas di dalam `applyCam`. Starter explainer sudah punya padanannya: `look()` = shot ke titik, `home()` = wide.
- Dunia/latar harus lebih luas dari frame (overscan) supaya klem tepi tidak mengunci shot.

## Pan 3D menyusur kalimat (§4)

Untuk 1 (maks 2) segmen istimewa: satu kalimat LEBIH LEBAR dari frame, kamera menyusurinya, tiap kata bangun saat dilewati.

```js
// x menaruh pivot di tengah frame; xPercent (relatif lebar kalimat)
// membawa kamera — bebas dari lebar font aktual
tl.set(line, {x:W/2, xPercent:-6, rotateY:10});          // parent: perspective
tl.to (line, {xPercent:-94, duration:2.9, ease:'power1.inOut'});
tl.to (line, {rotateY:-10,  duration:2.9, ease:'power1.inOut'});
// kata: dim → terang saat kamera lewat
tl.fromTo(words, {opacity:.2, yPercent:16, scale:.96},
  {opacity:1, yPercent:0, scale:1, duration:.55, ease:'power2.out',
   stagger: panDur/(nKata-1) * 0.95});
```

Kunci rasanya: kata di DEPAN kamera redup (~20%) menunggu, kata yang sudah dilewati tetap terang; `rotateY` berayun (bukan statis) supaya terasa dolly melengkung; kamera WebGL ikut geser `camX` searah untuk paralaks latar.

## Kamera mengikuti interaksi UI (§8)

```js
/* ui = pembungkus seluruh UI + kursor (position:relative; transform-origin:0 0), berada di dalam
   frame ber-overflow:hidden. target = elemen di dalam ui (ui sebagai offsetParent). */
const camTo=(ui,target,at,{s=1.8,dur=.8,fy=.45}={})=>{
  const W=ui.offsetWidth,H=ui.offsetHeight;
  const cx=target.offsetLeft+target.offsetWidth/2, cy=target.offsetTop+target.offsetHeight/2;
  tl.to(ui,{x:W/2-cx*s,y:H*fy-cy*s,scale:s,duration:dur,ease:'power2.inOut'},at);};
const camWide=(ui,at,dur=.9)=>tl.to(ui,{x:0,y:0,scale:1,duration:dur,ease:'power2.inOut'},at);
/* pola: camTo(ui,btn,T-.5) → klik di T → camWide(ui,T+.6) atau camTo(ui,panelBaru,T+.6,{s:1.3}) */
```

Kursor berada DI DALAM `ui` supaya ikut membesar bersama tombolnya. Target yang bersarang dalam elemen ber-posisi lain: hitung posisinya dengan menjumlahkan `offsetLeft/Top` sampai `ui`.
