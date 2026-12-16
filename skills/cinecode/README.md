<p align="center">
  <img src="docs/media/lockup.png" alt="cinecode" width="560">
</p>

<p align="center">
  <b>Kodla yazılmış filmler.</b><br>
  Kısa filmler, uzun YouTube videoları, reklamlar, açıklayıcılar ve müzik videoları. Fikri ve zevki sen getirirsin; bir yapay zekâ kodlama ajanı senaryoyu yazar, her kareyi kodla kurar, sesi tasarlar ve sana bitmiş bir MP4 verir.
</p>

<p align="center">
  <a href="README.en.md">English</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="#kurulum">Kurulum</a> ·
  <a href="#hızlı-başlangıç">Hızlı başlangıç</a> ·
  <a href="#sss">SSS</a>
</p>

<p align="center">
  <a href="https://github.com/sarpstar/cinecode/actions/workflows/tests.yml"><img src="https://img.shields.io/github/actions/workflow/status/sarpstar/cinecode/tests.yml?branch=main&label=tests&style=flat-square" alt="tests"></a>
  <img src="https://img.shields.io/badge/license-MIT-C37232?style=flat-square" alt="license: MIT">
  <img src="https://img.shields.io/badge/agents-Claude%20Code%20%C2%B7%20Cursor%20%C2%B7%20Codex%20%C2%B7%20Antigravity-1a1a1a?style=flat-square" alt="agents: Claude Code, Cursor, Codex, Antigravity">
  <img src="https://img.shields.io/badge/render-three.js%20%C2%B7%20ffmpeg-1a1a1a?style=flat-square" alt="render: three.js, ffmpeg">
  <a href="https://x.com/sarpstar"><img src="https://img.shields.io/badge/X-%40sarpstar-1a1a1a?style=flat-square&logo=x&logoColor=white" alt="X: @sarpstar"></a>
</p>

<p align="center"><sub>cinecode ile yapılmış filmlerden 30 saniye. Her kare başsız Chrome'da koddan üretildi. Galeri: <a href="docs/curated/films-gallery.md">docs/curated/films-gallery.md</a>.</sub></p>

Kendi bilgisayarında çalışır: en iyi **Claude Code**'da (masaüstü uygulaması, VS Code eklentisi, terminal), ayrıca **Cursor**'da; kullanıcılar Codex ve Antigravity gibi başka ajanlarda da çalıştırdı. Ücretli bir servis gerekmez; dış ses, yalnızca istersen, kendi Gemini anahtarını (ücretsiz kotası var), ElevenLabs'i ya da ücretsiz bir Türkçe sesi kullanır.

## Neler yapabilirsin

- **Kodla yapılmış kısa filmler.** Aklındakini tek cümleyle yaz; gerisini birlikte kurarsınız. Ajan fikrini, dünyadan rastgele çekilen gerçek bir şeyle buluşturur (bir müze eseri, bir hayvan, uzaydan bir fotoğraf, eski bir icat, tarihî bir yer, bir zanaat), böylece senin bile düşünmediğin yorumları getirir; öneriler daha önce yaptığın filmlerle karşılaştırılır, aynı filmi ikinci kez önermez. Filmin neyden yapılacağını sen seçersin (gerçek ışıklı 3B, 2B animasyon, boya, mürekkep, kâğıt, kil, hareketli grafik ya da piksel), görünümü gerçek filmlerden karelerle kurulmuş bir panodan seçersin; film bütünüyle kurulmadan önce ilk iki sahneyi görüp onaylarsın.
- **Uzun YouTube videoları** (on dakikayı aşan, Film modunda perdeler ve bölümler hâlinde): her iddiası kaynaklı araştırılmış bir metin, ilk dakikada açık bir soru ve merak haritası, senin dilinde, çiğ motor sesiyle değil filme ait bir ses işlemesiyle bir anlatıcı, açık arşivlerden fotoğraflar/haritalar/belgeler ve resmi olmayan yerde kod (kendini çizen haritalar, sayaçlar, şemalar, yeniden kurulan mekânlar), biçim isterse bölüm kartları, perde başına kulakla seçilen müzik, −14 LUFS mastering ve künye dosyası.
- **Reklam ve ürün filmleri.** Ürünün, renklerin, fontların, logon ve çağrı cümlen; ürün ayrıntısıyla kurulur, stüdyo çekimi gibi aydınlatılır, yazılım için arayüz kahraman planları; özgüllük testi filmin başka bir markaya uymasını önler; 9:16, 1:1 ve 16:9 sürümleri güvenli alanlarıyla gelir.
- **Sosyal medya için açıklayıcılar.** 30–60 saniyelik dikey filmler: ilk saniyede bir soru, açık lisanslı ve Türkçesi denenmiş font eşleşmesiyle kinetik yazı, çizgi çizgi kurulan şemalar, telefonda okunan sözcükler.
- **Müzik videoları.** Şarkını getir: vuruş ızgarası ölçülür, kesmeler ölçülere, vurgular vuruşlara oturur, her söz satırına bir görüntü.
- **Sevdiğin bir video gibi ama farklı:** biçimi ölçülür (kesmeler, tempo, ışık, renk), film o biçimle yeniden yapılır, onun karelerinden asla.
- **Kendi çekimlerinin kurgusu:** konuşan kafa ya da ekran kaydı, kelime zamanlı bir dökümden kesilir; duraklamalar kırpılır, grafikler sözcüklere oturur.
- **Tek formatta seri:** bir filmin formatını kaydedip sonraki bölümü o formatta yaparsın.

15 saniyelik bir klipten on dakikayı aşan filmlere kadar. Hızlı mod yaklaşık 3 dakikaya kadar bir filmi tek oturumda yapar; Film modu daha uzun filmleri onaylı adımlarla götürür. Film uzadıkça daha çok zaman ve kullanım ister.

## Nasıl çalışır

1. **Fikri söylersin.** Bir cümle yeter; eksiksiz bir brief doğrudan işe koyulur.
2. **Birkaç soru sorar** (fikrin okumaları, filmin neyden yapılacağı, süre ve format, görünüm, ses ve müzik); her birinde önerilen cevap ★ ile işaretli.
3. **Planı gösterir:** saniye saniye vuruşlar ve satır satır değiştirebileceğin bir yönetmen kartı. Sonra gerisi kurulmadan önce iki sahne, kare olarak.
4. **Taslağı render eder,** denetler (ilk kareden hareket, ses yüksekliği, okunurluk, tekrarlar), sana gösterir; bağımsız bir izleyici de onu soğuk gözle izler. Notların yalnızca dokundukları yeri değiştirir.
5. **Final:** tam boyut, −14 LUFS mastering ve video açıklaman için künye.

## İki mod

Ajan önce bunu sorar ve hedefine göre birini önerir.

| | **Hızlı mod** | **Film modu** |
|---|---|---|
| Tek satırda | tek dosyada tüm film, birkaç soru, düşük çözünürlüklü taslak, 1–2 revizyon | önce yol haritası ve senaryonun tamamı onaylanır; üretim ya aşama aşama senin onayınla ya da tek seferde taslağa kadar; araştırma, katmanlı ses |
| En uygun | bir dakikanın altındaki her iş, marka ve müşteri işleri dahil; sosyal medya klipleri, anlatım videoları, reklamlar, yaklaşık 3 dakikaya kadar işler; kısa bir filmin ilk taslağı dakikalar içinde, yaklaşık 3 onay | birden çok sahneli, araştırmalı ya da arşiv malzemeli uzun filmler: belgeseller, dış sesli işler, festival kısaları; aşama aşama yaklaşık 6–8 onay, tek seferde yaklaşık 3 onay |
| Nasıl | birkaç soru → isteğe bağlı araştırma → plan metin olarak → iki sahne kare olarak → düşük çözünürlüklü taslak → en fazla 2 revizyon turu → final render | 6 soru → yol haritası → senaryo → stil karesi → animatik → render; aşama aşama ya da doğrudan taslak |
| Görüntü | tek, kendi kendine yeten `film.html`: zamanın fonksiyonu olarak sahneler, Canvas 2D ya da three.js / WebGL, ekran yazısı | sekiz görünüm ön ayarlı three.js sahneleri, plan plan render |
| Ses | ilk sürümden itibaren tasarlanmış, aynı dosyada (Web Audio, çevrimdışı render): her sahneye bir ortam sesi, görüntünün işaret tablosuna kilitli efektler, ortak bir yankı, düzenleme tablosundan müzik | tasarlanmış ses kimliği: katmanlı fonlar, efekt, doruk anları, anlatıcı ve müzik |

Hızlı modda başlayıp bir filmi sonra Film moduna taşıyabilirsin: vuruşlar yol haritası olur. Tam tablolar ve adım adım akışlar: `docs/curated/modes-and-purposes.md`.

## İki amaç

Modla birlikte sorulur: mod işin ne kadar derin gideceğini, amaç nasıl bir film olacağını belirler. Sonrasındaki her şey (soruların önerileri, referanslar, onay noktaları, kontroller) amaca göre ilerler.

| | **Sinematik film** | **Reklam & ürün** (marka, lansman, tanıtım, explainer) |
|---|---|---|
| Hedef | çekilmiş gibi görünen, render gibi durmayan bir hikâye, his ya da sanat işi | tek bir özneye ait, kimin olduğunu ve sonra ne yapılacağını net söyleyen bir film |
| Görüntü | sığ alan derinliği ve lens karakteri, gren, operatör ataleti; istersen (varsayılan kapalı) hızlı hareketlerde 180° hareket bulanıklığı, kitin kendi baskı eğrisiyle film tonu ve gate weave; her plan için seçilen kamera hareketleri | özgüllük ve rakip testi, ekranda isim etiketleri (alt üçte bir), yazılım için arayüz kahraman planları, markanın renkleri ve yazı tipleri (açık yazı tipleri Fontsource'tan; kendi marka yazı tipin yerelde kalır), harekete çağrılı kapanış kartı |
| Ses | ortam sesi önde, bir imza ses, müzik senin seçimin | varsayılan: dış ses + müzik |
| Teslim | seçtiğin format | güvenli alanlarıyla 9:16, 1:1 ve 16:9 sürümler |

Ayrıntılar: `references/purpose-cinematic.md`, `references/purpose-ad.md`, `references/footage-edit.md`. Hareket, kamera dili, yazı tipleri, ses senkronu, kanca, plan başına tek eylem ve kontroller ikisinde ortaktır.

## Neler var

Yazım sistemi (önce çoğalt sonra seç, dönüşü varsa net dönüş, sonu önce yaz, anlatma göster, kelime bütçesi, İngilizce ve Türkçe yasaklı klişe listesi, sesli okuma ve %30 kısaltma turu, ilk kez izleyen gözüyle kontrol), adlandırılmış kamera ve geçiş sözlüğü, deterministik zaman çizelgeli ve Web Audio sesli Hızlı mod başlangıcı, sekiz görünüm ön ayarı ve özel görünüm yolu, filme ait bir ses işlemesi, yön panosu, zevk günlüğüyle tasarımcı düzeyinde tipografi, ses tasarımının temelleri ve küçük, bağımlılıksız araçlar. Tam liste: `docs/curated/features.md`.

**Yerleşik kurallar (iki modda da):** ilk 2 saniye ilk kareden itibaren hareketlidir (ölçülür); her kare zamanın saf bir fonksiyonudur (yeniden render birebir aynıdır); dışarıdan gelen her dosya indirildiği anda lisans satırı alır; uzun renderlar durum dosyasıyla arka planda çalışır; ajan tam boy kareler yerine küçük temas sayfalarına bakar, bu da maliyeti düşük tutar.

## Gereksinimler

- Bilgisayarında araç çalıştırabilen bir yapay zekâ kodlama ajanı: **Claude Code** (masaüstü uygulaması, VS Code eklentisi ya da terminal); **Cursor** ya da araç çalıştırabilen başka bir ajan (Codex, Antigravity…) da olur. claude.ai'deki normal sohbet bilgisayarında araç çalıştıramaz; Claude Code çalıştırır (ffmpeg, Chrome, betikler).
- Node.js 22+, Python 3.9+, ffmpeg ve Google Chrome (ya da Chromium / Edge); eksik olanı ajan senin onayınla kurar. Başka bir şey gerekmez, Windows'ta da: kit Claude Code'un kendi PowerShell'inde çalışır, bash istemez; Git yalnızca kiti kurmak ve güncellemek için kullanılır, film üretiminde değil. Kitin bekçisi bir Claude Code oturumunda çalışmıyorsa filmin kurulumu GUARD OFF der (testler her gönderimde Windows ve Linux'ta, her değişiklikten önce macOS'ta çalışır; Windows'ta baştan sona bir film henüz denenmedi). Kancalar güncel bir Claude Code ister (2.1.295 ve sonrası); daha eski bir sürümde bekçi devreye girmeyebilir, film yine çalışır.
- Chrome'un kullanabildiği bir GPU (güncel her Mac ya da sürücüsü çalışan bir PC).
- Disk alanı: Hızlı mod kareleri doğrudan MP4'e aktardığı için birkaç yüz MB yeterli; Film modu render sırasında film başına birkaç GB ister.

Biri eksik mi? Yine de başla: ajan önce bilgisayarı kontrol eder ve eksik olanı kurmayı önerir (bir şey kurmadan önce sorar). Başka hiçbir şey kurulmaz: betikler yalnızca yerleşik modülleri kullanır, three.js sabitlenmiş kütüphane sürümlerini CDN'den yükler. İstersen bedava Türkçe sesler (EMA Lightning, VoxCPM2, Ahenk) isteğe bağlıdır; bkz. `docs/curated/install-and-requirements.md`.

## Kurulum

Claude Code'u aç (masaüstü uygulamasında **Code** sekmesi, VS Code eklentisi ya da terminal) ve şunu yaz:

> cinecode skill'ini https://github.com/sarpstar/cinecode adresinden kur

Kiti GitHub'dan git ile `~/.claude/skills/cinecode` klasörüne çeker (Windows: `%USERPROFILE%\.claude\skills\cinecode`); git'i olmayan bir Windows bilgisayarda önce senin onayınla git'i kurar (`winget install --id Git.Git -e`). Sonra yeni bir sohbet aç. Daha sonra **"cinecode'u güncelle"** demen en yeni sürümü getirir. Yalnızca tek bir yere kur; ajan iki kopya görmesin.

Elle, tek satırda aynısı:

```bash
git clone https://github.com/sarpstar/cinecode.git ~/.claude/skills/cinecode
```

Beceri gündelik film, animasyon ve reklam cümleleriyle başlar ("kısa film", "animasyon", "reklam filmi", "ürün videosu", "tanıtım videosu", "make a short film", "product video", "ad"). Ajan başına kurulum adımları: `docs/curated/install-and-requirements.md`.

## Hızlı başlangıç

1. Ajanında boş bir klasör aç.
2. Fikrini yaz. Tek zorunlu şey fikir; gerisini bilmiyorsan boş bırak, ajan sorar:

   ```text
   cinecode ile bir film yapalım: <ne anlatsın, bir iki cümle>.

   (İstersen ekle, bilmiyorsan boş bırak; kit eksik olanı sorar:)
   Süre: <15 sn / 1 dk / 5 dk…>
   Nerede gösterilecek: <Instagram dikey / YouTube yatay…>
   Ses: <dış ses olsun / olmasın / kendi şarkım: dosya>
   Görünüş: <aklındaki bir film, fotoğraf, ressam ya da "sen öner">
   ```

   Modu yazma: ajan işin büyüklüğüne göre önerir. Ne kadar az yazarsan o kadar çok sorar; her şeyi eksiksiz yazarsan (vuruşlar, metin, süre, biçim) soru sormadan taslağa geçer.
3. Modu ve amacı seç (sinematik film ya da reklam & ürün), soruları bir iki kısa turda yanıtla (önerilen seçenek ★ ile işaretlidir).
4. Her kontrol noktasında onayla ya da değiştir. Bitmiş film, film klasörünün en üstüne `<başlık>.mp4` olarak gelir.

## SSS

**Yalnızca kod mu, hibrit mi?** Esas olan kod: görüntüler kodla üretilir, model maliyeti yoktur. Film uzadıkça ve gerçek olaylara dayandıkça, kodun gösteremediği yerlere gerçek malzeme girer: ajanın açık arşivlerde (Wikimedia Commons, Internet Archive, NASA, müzeler) kendi bulduğu görüntüler ve fotoğraflar, Pixabay'den stok fotoğraf ve videolar (ücretsiz anahtarın, bir kez sorulur); her biri lisansıyla kaydedilir ve kredisi yazılır. Ses için kit kayıt bir müzik ve hazır ses efektleri önerir (ücretsiz CC0 kütüphaneler); tamamen kodla üretilmiş ses de seçebileceğin bir tercih. Kendi çekimlerini, fotoğraflarını ve kayıtlarını ekleyebilirsin. Bir görsel ya da video üreticiyi (Higgsfield, fal ya da başka biri) kendin bağlarsan, ajan onu yalnızca sen istediğinde, son çare olarak kullanır; hiçbir zaman önermez. Yakın planda yüzler en iyi stilize ya da siluet olarak çalışır.

**API anahtarımı her film için girmem mi gerekiyor?** Hayır. Dış ses ilk kez gerektiğinde bir kez girersin: ajan anahtar dosyasını metin düzenleyicinde boş bir `GEMINI_API_KEY=` satırıyla açar; anahtarı `=` işaretinden sonra yapıştırıp kaydedersin (ya da terminalde `python3 tools/keys.py set GEMINI_API_KEY`, yazarken görünmez). Sonraki bütün filmler onu kullanır. Eski bir filmin `.env` dosyasına koyduğun anahtarlar `keys.py import` ile oraya taşınır. Anahtarlar asla bir film klasörüne ya da repoya girmez.

**Neler yapabildiğini nasıl öğrenirim?** Sor: "neler yapabilirsin?". Kısa bir menü gelir: kısa film, reklam ya da ürün videosu, kendi şarkına müzik videosu, bir videoya benzeyen film, kendi çekiminin kurgusu, kayıtlı formatla yeni film, stillere göz atmak. Ya da doğrudan ne istediğini söyle ("bu şarkıya klip yap"); ajan doğru yoldan ilerler.

**Hangi modu seçmeliyim?** Bugün bitmiş bir film istiyorsan ya da sık paylaşıyorsan Hızlı mod; tek bir iş olabildiğince iyi olmalıysa Film modu. Ajan hedefine göre birini önerir.

**Bir film ne kadar sürer?** Hızlı modda 30 saniyelik bir film kısa bir oturumdur: birkaç soru, bir plan, bakılacak iki sahne, hızlı bir taslak, sonra final render (her biri saniyelerle dakikalar arası). Film modunda 30 saniyelik bir film genellikle birkaç oturumdur: görüşme ve yol haritası dakikalar sürer, senaryo ve stil karesi bir oturum, 30 saniyelik filmin renderı güncel bir GPU'da dakikalar alır. Zamanın çoğu senin notlarına gider; amaç da bu.

**Güçlü bir GPU gerekir mi?** Güncel her Mac (Apple silicon) ya da sürücüsü çalışan bir PC yeterli. Ajan bunu başta kontrol eder (`capture.mjs --probe`). Başsız Chrome'da GPU yoksa render CPU'ya düşer: test için yeterli, tüm film için yavaş.

**Kendi referanslarımı kullanabilir miyim?** Evet: görselleri `refs/` içine, linkleri ya da film adı + dakikayı `refs/links.txt` içine bırak. Telif hakkı olan referanslar yalnızca hava/ton için kullanılır, karelere asla girmez.

**Filmlerimi ticari olarak kullanabilir miyim (reklam, müşteri işi, para kazanan kanal)?** Kit açısından evet. Kitin dağıttığı ya da bulduğu her font, ticari kullanıma izin veren ve ekranda ya da açıklamada hiçbir atıf istemeyen bir lisansla gelir (SIL OFL, Apache, MIT, Ubuntu Font Licence, CC0); font görüntüde kullanılır, dosya olarak satılmaz ya da paylaşılmaz. Seçilmiş fontlardan dördü Fontshare'den gelir (ITF Free Font License): ticari iş için de ücretsizdir, ama dosyalarını kendin indirirsin ve başkasına vermezsin; kit bütün font dosyalarını git'in dışında tutar. Ajanın bulduğu referanslar yalnızca his ve biçim içindir; bir görsel ya da ses filme yalnızca izin veren bir lisansla girer ve `LICENSES.csv`'ye yazılır. Kendi logoların, marka fontların, çekimlerin ve şarkıların senin sorumluluğundadır. Açık müzik ve görseller: kit yalnızca kamu malı, CC0 ve CC BY malzeme, görsellerde CC BY-SA da alır (müzikte önce CC0), her lisansı kaydeder ve her finalin yanına video açıklaması için krediyi yazar; yayınlamadan önce bir eserin kaynak sayfasına bak ve kredi dosyasını filmle sakla (CC BY bir parçaya gelen YouTube Content ID talebine cevabı odur). Filmi yayınlayan, lisanslarından sorumludur; kit olduğu gibi sunulur (MIT lisansı). Bu bir hukuki tavsiye değildir.

**Kredileri nereye yazarım?** Videonun açıklamasına (YouTube) ya da gönderi metnine (Instagram, TikTok, X); görüntünün üstüne hiçbir yere değil. Her final filmin yanına `<film adı>-credits.txt` bırakır: olduğu gibi yapıştır. Kamu malı ve CC0 malzeme satır gerektirmez (dosya yine de kısaca yazar); CC BY ve CC BY-SA malzemenin satırı gerekir, dosya lisans linkiyle birlikte yazar. Bir platform bir parçaya ya da görsele itiraz ederse cevabın da bu dosyadır.

**Filmlerim nereye gidiyor? Filmim nerede? Git bilmem gerekir mi?** Bitmiş film, film klasörüne `<başlık>.mp4` olarak gelir; ajan sana yolu verir ve ihtiyacın olan tek dosya odur. Filmler, ajanı başlattığın klasöre gider ve "devam et" dediğinde adlarıyla listelenir. Git'e hiç dokunman gerekmez: kuruluysa ajan filmin metin dosyalarının yerel bir geçmişini tutar (kötü bir düzeltme geri alınabilsin diye); hiçbir yere yüklenmez, videolar da bu geçmişe girmez. Tam cevaplar: `docs/curated/faq-detail.md`.

**Bir filmi beğendim, sonraki aynı formatta olabilir mi?** Evet. Finalden sonra "formatı kaydet" de; sonraki seferde "aynı formatta" de. Görünüm, font, ses, kamera dili ve ritim korunur, yalnızca fikir sorulur; sahneler ve sözler yeni fikre göre baştan yapılır. Formatlar senin bilgisayarında kalır (`~/.cinecode/formats`).

**Ne kadar token harcar, nasıl görürüm?** Bir film, ajanın kod yazıp render edip kontrol ettiği uzun bir sohbettir: Hızlı modda 30–60 saniyelik bir film genellikle 100–250 adım sürer. Her adım bütün sohbeti yeniden okur; bunun çoğu önbellekten gelir ve ucuzdur, ama sohbet uzadıkça her adım büyür. Bu yüzden kit, bir aşama bitip sohbet büyüdüğünde yeni bir sohbette devam etmeyi önerir; film dosyalarında yaşadığı için hiçbir şey kaybolmaz. Film klasöründe `python3 tools/usage.py` her sohbetin token dökümünü gösterir (Claude Code). Film için gerekmeyen skill ve bağlayıcıları kapatmak her adımı ucuzlatır. Tam cevap: `docs/curated/faq-detail.md`.

**Hangi diller?** Ajan senin dilinde yanıt verir. Altyazı sen istemezsen kapalıdır (en fazla iki dil, alt alta).

**Çevrimdışı?** Render, miks ve kontroller çevrimdışı çalışır; Hızlı mod başlangıç dosyası da öyle (Canvas 2D, Web Audio). Aramalar ağ ister (referanslar, müzik, ilk font ve stil indirmeleri; sonra önbellekte kalır). three.js sahnesi kütüphaneleri için bir kez ağa ihtiyaç duyar (ya da yerel bir kopya, bkz. `references/looks.md` §6); `starter/index.html` hiçbir şeye ihtiyaç duymaz. Tam cevap: `docs/curated/faq-detail.md`.

## Testler

Kit klasöründe `python3 -m unittest discover -s tests` çalıştır; gerçek Chrome ve ffmpeg testleri için başına `CINECODE_BROWSER_TESTS=1` ekle. Test takımı her gönderimde Windows ve Ubuntu'da da çalışır. Bir sorun görürsen GitHub'da bildir.

## Emeği geçenler

Sarp Yıldız ([@sarpstar](https://github.com/sarpstar)) tarafından, Claude ile birlikte Claude Code ve Cursor içinde yapıldı. MIT lisansı, bkz. [LICENSE](LICENSE). [three.js](https://github.com/mrdoob/three.js) (MIT) ve [pmndrs/postprocessing](https://github.com/pmndrs/postprocessing) (Zlib) üzerine kuruludur; render sırasında yüklenir, pakete dahil edilmez. Stil tarifleri lemo-opuscar'dan (LemoLab, MIT); vuruş ızgarası ve müzik videosu dersleri opus-video-skills'i (MIT) izler, bu kit için yeniden yazıldı; kayıtlı enstrümanlar ve hazır ses efektleri CC0'dır; yazı tipleri Fontsource'tan gelir. Tam atıflar: `docs/curated/credits.md`.
Depo: [github.com/sarpstar/cinecode](https://github.com/sarpstar/cinecode)

## Detail Files

Bu sayfanın dışında yaşayan ayrıntılar. Her birini `muse.read` ile aç:

- `docs/curated/films-gallery.md` — makara ve cinecode ile yapılmış filmlerin galerisi (12 film, türleri ve süreleriyle). Kitin neler ürettiğini görmek için aç.
- `docs/curated/modes-and-purposes.md` — iki mod ve iki amacın tam tabloları, Hızlı mod adım adım akışı, Film modunun altı adımı, yerleşik kurallar ve işi kimin yaptığı (yardımcılar, bağlam disiplini, bekçi kancaları). Bir üretim akışını yürütürken ya da mod/amacı ayrıntılı seçerken aç.
- `docs/curated/features.md` — tam "Neler var" listesi: yazım sistemi, kamera sözlüğü, Hızlı başlangıç, görünüm ön ayarları, ses işlemesi, yön panosu, tipografi, ses, araçlar. Bir özelliği tam okumak istediğinde aç.
- `docs/curated/install-and-requirements.md` — ajan başına kurulum adımları (masaüstü uygulaması, VS Code eklentisi, terminal, Cursor, diğer ajanlar) ve bedava Türkçe sesler (EMA Lightning, VoxCPM2, Ahenk). Belirli bir ajana kurarken ya da anlatım seslerini ayarlarken aç.
- `docs/curated/repo-layout.md` — depo ağacı, kitin kurduğu film klasörünün düzeni ve her şeyin nerede saklandığı (`~/.cinecode/`). Bir dosya ya da betik ararken aç.
- `docs/curated/faq-detail.md` — daha uzun SSS cevapları (filmlerin nereye gittiği, tokenlar, çevrimdışı) ve test takımının çalıştırılması. Kısa cevap yetmezse aç.
- `docs/curated/credits.md` — tam atıf listesi (three.js, lemo-opuscar, opus-video-skills, motion-graphics-skills, VCSL, Fontsource ve yeniden yazılan bütün kaynaklar). Tam künye için aç.
