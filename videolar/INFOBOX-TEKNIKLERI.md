# InfoBoxTr'den öğrenilen teknikler (06.12.2026)

Dayanak: İshak Paşa Sarayı Shorts'u (kapak + videonun 3 otomatik karesi), İstanbul Havalimanı karesi ve kanalın Shorts listesi (40 video, başlık + izlenme).
Video, YouTube giriş duvarı yüzünden indirilemedi. Ses ve tam kurgu incelenemedi.

## 1. Format: "Sıfırdan İnşa Et"
- Başlık kalıbı: **"X'i Sıfırdan İnşa Et 🏔️ [en küçük başlangıç]'tan [büyük sonuca]"**
  (Bir Ocaktan Sürgüne Giden Saraya · Bir Seccadeden Dev Kubbeye · Bir Çadırdan Yeni Saraya · Bir Taş Yığını İstanbul'un Simgesi Nasıl Oldu?).
- Hikâye en küçük birimden başlar (tek ocak, tek çadır), her ihtiyaç yeni bir parça ekler. Biz de bunu "sorun → çözüm" ile yapıyoruz.
- Başlıkta somut sayı: "106 metre", "42 km bavul bandı", "33 saatlik büyük göç", "828 metre".
- Paylaşım çağrısı: "BU BANKTA OTURAN ARKADAŞINA GÖNDER" (Kız Kulesi 350 B). Yorum değil, **paylaşım** istiyor.

## 2. Ekran dili
- **Üstte yapım takip çubuğu (HUD):** "KULE · 90 m ✓", "YERALTI BORUSU · ≈105 km ✓". Oyun gibi: parça bitince yeşil tik. → `ib.hud()`
- **Tek kelime altyazı, ekranın ortasında:** büyük beyaz harf, kalın siyah kontur ("Misafir", "Gelmez", "Lale", "Yalnız"). → `ib.caption_mid()`
- **Kısa turuncu nesne etiketleri** (çizgisiz, nesnenin üstünde): HIRSIZ, LALE, HİDRANT, YAKIT BORUSU.
- **Espri etiketleri:** "FATURA: 0 ₺" (ısınma sahnesinde). Bizdeki "KİRA: YOK" ile aynı fikir.
- **Karakterler:** misafir, hırsız, yolcu. Her sorunu bir insan yaşıyor. → şablondaki `kisi()`
- **Kesit:** toprak altındaki boru turuncu parlıyor (bizim kesit dilimizle aynı).

## 3. Kapak
- Turuncu hap: **"SIFIRDAN İNŞA ET"**. Altında 3 satır soru (beyaz + SARI vurgu satırı): "DAĞLARIN ORTASINDA / BU SARAY / NASIL ISINDI?".
- Altta ölçü hapı: "≈1.900 METRE".
- En altta kırmızı şerit, 3 sayı yan yana: "… MADENİ · 42 KM BANT · 3 BİN SAHTE …". Marka adı en altta küçük.

## 4. Konu verisi (izlenme)
- 1 M+: Avrasya Tüneli 1,9 M · Süleymaniye 1,1 M (ayrıca kıssa videoları 1,9 M).
- 250 B+: İstanbul Havalimanı 441 B · Kız Kulesi 350 B · Yusufeli Barajı 303 B · KKTC Su Projesi 266 B.
- Düşük: kale ve küçük yapılar (40–100 B).
- **Sonuç:** İstanbul simgeleri + modern dev mühendislik projeleri en çok izleniyor.
- **InfoBox'ın işlediği konular (kopyalamamak için uzak dur):** Avrasya, Süleymaniye, Havalimanı, Kız Kulesi, Galata, Topkapı, Rumeli Hisarı, 1915 Köprüsü, Yusufeli, KKTC su, Van Kalesi, Mersin Kızkalesi, İshak Paşa, Gaziantep Kalesi, Sultanahmet, Hürrem Hamamı, Burj Halife.
- **Bizim için boş alan:** Yerebatan Sarnıcı, Marmaray, Atatürk Barajı, Osmangazi Köprüsü, Ovit/Zigana tüneli, Nemrut heykelleri, Ani, Dara, Safranbolu.

## 5. Bizde uygulanacaklar (sıradaki videodan itibaren)
1. Başlık: "X'i Sıfırdan İnşa Et + küçükten büyüğe" ve en az bir sayı.
2. Rozet yerine **HUD yapım çubuğu**. Altyazı **ortada tek kelime**.
3. Her sorunda bir **karakter** (keşiş, usta, yolcu).
4. Kapak: turuncu "SIFIRDAN İNŞA ET" hapı + 3 satır soru + ölçü hapı + 3 sayılık şerit.
5. Sabit yorum ve açıklamada **paylaşım çağrısı**.
6. Referans kanalın metnini, sahne sırasını ve konularını kopyalama. Teknik ilham, içerik bizim.

---
# Ömer Desezen – AI kanalından öğrenilenler (07.12.2026)
Dayanak: 3 videonun (Boğaz'dan gemiler 91 B, uçaklar nasıl çarpışmıyor 403 B, internetin yolculuğu 99 B) otomatik kareleri + 17 Shorts'un başlık/izlenme listesi. Videolar giriş duvarı nedeniyle indirilemedi; ses ve tam kurgu incelenemedi.

## Format: "Görünmeyen sistem nasıl çalışır?" (bizim Konsept 1)
- Başlık: gündelik bir şeyin görünmeyen tarafına soru: "Yüzlerce uçak birbirini görmeden nasıl çarpışmıyor?", "Temassız kart nasıl çalışır?", "Bir web sitesi 1 saniyede nasıl açılır?".
- **Tek nesnenin yolculuğu:** bir fotoğraf / veri paketi / gemi baştan sona takip edilir (telefon → baz istasyonu → fiber kablo → okyanus altı → sunucu).
- En çok izlenenler: uçak trafiği (403 B), internet (99 B), Boğaz gemileri (91 B). Yazılım/yapay zekâ konuları 1–6 B'de kalmış → **somut, fiziksel, büyük sistemler** kazanıyor.

## Ekran dili
- **Gece / koyu lacivert palet**, parlayan turuncu ve camgöbeği ışık izleri, ışıma (bloom). → `ib.bloom()` / `finish(glow_fx=…)`
- **Sağ üstte canlı telemetri sayacı:** küçük etiket + büyük turuncu sayı ("İSTANBUL – ANTALYA 498", "FOTOĞRAFIN ALDIĞI YOL 8.042 km"). Video boyunca artar → izlemeye devam ettirir. → `ib.telemetry()`
- **Gerilim geri sayımı:** "ÇARPIŞMAYA 29 sn". → `ib.countdown()`
- **Renkli yön okları + tek kelime komut:** "↑ TIRMAN" / "↓ ALÇAL".
- **Parlayan yol çizgisi:** nesnenin izlediği rota ışık iziyle çiziliyor. → `ib.glow_path()`
- **Gece Dünya küresi** üzerinde şehir ışıkları ve şehirler arası parlak yaylar. → `globe3d` (sun arkada, night düşük) + `glow()`
- **İnce çizgili açıklama etiketleri** (fiber kablo kesiti: "bakır", "cam lifler").
- **Altyazı alt bantta karaoke:** cümle görünür, söylenen kelimeler beyaz, o anki kelime turuncu, sıradakiler soluk. → `finish(caption="karaoke")`
- Kanca: büyük başlık + hız çizgili ışık efekti ("ŞU AN TEPENDE YÜZLERCE UÇAK").
- Gerçek uydu görüntüsü (Google Earth, kaynak yazılı) ile 3D sahne arasında geçiş. Bizde: DEM/harita motoru.

## Bizde uygulanacak
1. Konsept 1 videolarında "tek nesnenin yolculuğu" + telemetri sayacı + parlayan rota.
2. Gece paleti + bloom, uygun konularda (uzay, şehir, ağlar).
3. Gerilim varsa geri sayım.
4. Karaoke altyazıyı ortada tek kelime altyazıyla dönüşümlü dene; ölçümde hangisi iyi çıkarsa standart yap.

---
# 3D Anlattık (@3danlattik) kanalından öğrenilenler (07.12.2026)
Dayanak: 30 Shorts'un başlık + izlenme listesi, 4 videonun otomatik kareleri (hamam 2,6 M, otopark 1,4 M, hapisten kaçış 1,2 M, Sümela 53 B). Videolar giriş duvarı nedeniyle indirilemedi.

## En önemli bulgu: konu seçimi
- Format: **"Bir X nasıl Y'ye dönüşür?"** En küçük başlangıç (boş arsa, oda, ip, çukur, ağaç) adım adım büyüyor.
- **Gündelik hayat + Türkiye'ye özgü sahneler milyonları buluyor:** hamam 2,6 M · boş arsa → otopark 1,4 M · ağaç → köy okulu 1,4 M · yer şeridi → metrobüs 1,2 M · duş → hapisten kaçış tüneli 1,2 M · ip → asansör 803 B · apartman → depreme dayanıklı 513 B · dolandırıcı Galata Köprüsü'nü satar 452 B · Escobar hapishanesi 434 B · fıçı → denizaltı 385 B.
- **Anıtlar çok daha az izleniyor:** Yerebatan 47 B, Sümela 53 B, Göbeklitepe 45 B, Ayasofya 38 B, Marmaray 37 B, Topkapı 73 B (Derinkuyu 195 B istisna).
- Sonuç: izleyici **kendi hayatından tanıdığı bir şeyin** (hamam, otopark, dolmuş, asansör, diyafon) arkasındaki hikâyeyi daha çok izliyor. Suç/kaçış/dolandırıcılık hikâyeleri de çok güçlü.
- Bu kanalın işlediği konular (kopyalamamak için): hamam, otopark, köy okulu, metrobüs, hapisten kaçış, asansör, deprem, Galata Köprüsü dolandırıcısı, Escobar, fıçı denizaltı, dolmuş, kahvaltı, diyafon, ilk havalimanı, Pamukkale, Mihrimah, Topkapı, yalı, Yerebatan, Sümela, Göbeklitepe, Derinkuyu, Marmaray, Ayasofya, Diyarbakır Surları, Kolezyum, mağara ev.

## Ekran dili
- **Tipli Türk karakterleri:** kasketli bıyıklı yelekli amca (otoparkçı), peştamallı hamamcı, başörtülü teyze, balkonda komşular. Her sorunu bir karakter yaşıyor ve tepki veriyor. → `ib.karakter(tip=..., ifade=...)`
- **Komik süper yakın plan:** ekranı dolduran iri gözlü yüz (hamam böceği!) – kısa ara çekim. → `ib.yakin_yuz()`
- **Baş üstünde "?" / "!"**: karakterin düşündüğü an. → `ib.emote()`
- **Zemin altını açan kesit:** mermerin altındaki külhan ateşi, hücrenin altındaki tünel. → `ib.kesit_ac()`
- **Sayı damgası:** "20 ARABA", "14. YY" (sarı, kalın).
- Altyazı: ortada tek kelime (bizdeki caption_mid ile aynı).
- Tanıdık gerçek ayrıntılar: "satılık" afişli balkon, plastik sandalye, tente, kombi.

## Bizde uygulanacak
1. Konu listesine **gündelik hayat** konuları ekle (Türkiye'ye özgü, bu kanalın yapmadıkları): simit tezgâhı, çay ocağı, vapur iskelesi, pazar yeri, apartman kapıcısı yerine site güvenliği, kombi, köy çeşmesi, dolmuştan minibüse, AVM, çarşı, berber, fırın (taş fırın → ekmek fabrikası).
2. Her videoda en az 2 **tipli karakter** + tepki (ifade, emoji balonu).
3. Bir komik yakın plan ara çekimi (0,5–1 sn).
4. Uygun yerde "zemin altını aç" kesiti.

---
# InfoBoxTr – 2. inceleme: gerçek 3D kalite (07.12.2026)
Dayanak: "En Ucuz Kilometre Hangisi?" + kanalın 48 Shorts'u (başlık/izlenme) + 6 videonun otomatik kareleri ("Bu Videolar Nasıl Yapılıyor?" kamera arkası dahil). Video indirilemedi.

## Neden bu kadar kaliteli görünüyor?
1. **Gerçek 3D sahne (Blender tarzı):** PBR malzeme, güneş + gökyüzü ışığı, yumuşak gölge, alan derinliği (arka plan bulanık), altın saat ışığı. Kamera arkası videosunda "MODEL · DOKU · RENK · RENDER – HER KARE AYRI AYRI", "3.988 final kare (Avrasya)" yazıyor → ~133 sn, 30 fps, kare kare render.
2. **Röntgen (x-ray) malzeme:** yarı saydam yeşil araba gövdesinin içinde batarya/motor görünüyor.
3. **Kesit binalar:** ön duvarı alınmış evler, içi ışıklı odalar (kar gecesi, sıcak pencere ışığı).
4. **Gerçekçi 3D insanlar:** rigli, yürüyen/konuşan karakterler (hazır karakter + hareket kütüphanesi).
5. **Simülasyon:** kuru havuz duvarından fışkıran su, dalga, tozlar.
6. **İnşaat makineleri:** tünel açma makinesi, vinç, ekskavatör; parçalar yerine oturuyor.
7. **Ekran dili:** üst HUD çubuğu + kırmızı uyarı rozetleri ("YASAK · 1.1.2026 !", "+10 TON !"), "!" işaretli nesne uyarısı, kırmızı X, ortada tek kelime altyazı (artık daha küçük, alt-orta), turuncu nesne etiketleri, sonda "TEBRİKLER! + proje adı".
8. **Konu:** dev yapılar "Sıfırdan İnşa Et" (Avrasya 1,9 M, Yerebatan 1,3 M, Süleymaniye 1,1 M) + günlük hayat karşılaştırmaları ("En ucuz ısınma" 120 B) + kıssa videoları (2 M).
9. **Dikkat:** InfoBox sen dilini zaten kullanıyor ("Üçüncüsünü Sen Kurdun", "Yerin Sekiz Kat Altına Saklandın") ve Galata (154 B), Sümela, Yerebatan, Derinkuyu, Ayasofya'yı işledi. Bu konulardan ve başlık kalıplarından uzak duracağız.

## Bizde uygulanabilirlik (test edildi)
- Bulutta **Blender 5.3 (bpy)** kuruldu ve çalışıyor (`uretim-araclari/blender-bulut/test_sahne.py`).
- Cycles CPU, 16 örnek + gürültü giderme: **540×960'da 3,8 sn/kare**, 1080×1920'de ~23 sn/kare. EEVEE bulutta GPU olmadığı için yavaş (95 sn).
- 80 sn video ≈ 2.400 kare → yarım çözünürlük + büyütme ile **~2,5 saat arka plan render**. Yazılar (HUD, altyazı, etiket) ib.py ile 3D karelerin üstüne basılır.
- Kullanıcının PC'sinde (GTX 1050 Ti, EEVEE) aynı sahne çok daha hızlı render edilir.
- Eksik: hazır 3D insan/araç modelleri (CC0 kütüphaneler için ağ izni gerekebilir); şimdilik sahne nesneleri kodla üretilir.

---
# 3D Anlattık – 2. inceleme: 3D üretim kalitesi (12.12.2026)
Dayanak: "Bir mezar nasıl kaleye dönüşür?" (112 B) + son 30 Shorts listesi + 6 videonun otomatik kareleri (kervansaray, fıçı-denizaltı, otopark, metrobüs, köy okulu, yalı). Video indirilemedi.

## Görüntüyü kaliteli yapan şeyler
1. **Hazır 3D varlık kütüphanesi:** arabalar, otobüs, mobilya, ağaçlar, deve, aslan, martı, fıçı, fener. Hepsi sıfırdan modellenmemiş; low-poly/yarı gerçekçi hazır paketler (düzenli, tutarlı stil).
2. **Rigli 3D insanlar:** yürüyen, oturan, işaret eden, merdiven çıkan karakterler; aynı modeli farklı renk giysilerle çoğaltıyorlar (yeşil-siyah-mavi-kırmızı Osmanlı askerleri).
3. **Gerçek gökyüzü (HDRI):** bulutlu mavi gök, yumuşak güneş; arka planda uzak tepeler.
4. **Doku:** kumtaşı, çatlak toprak, çim, asfalt, tuğla – hepsi gerçek fotoğraf dokusu (PBR).
5. **Su:** dalgalı, saydam, dipte ışık desenleri (kostik) olan turkuaz su.
6. **İzometrik kesit:** çatısı/ön duvarı açık oda; içeride mobilya ve insanlar (mahkeme, yalı içi).
7. **Kuşbakışı plan:** futbol sahası ölçeğiyle "117 M / FUTBOL SAHASI 105 M" karşılaştırması.
8. **Ekran dili:** ortada tek kelime altyazı (beyaz, siyah kontur), sarı büyük sayı ("20 ARABA", "117 M"), turuncu nesne etiketi ("SAFRA DEPOSU"), "TEBRİKLER".
9. **Konu:** gündelik hayat yine en güçlü (otopark 1,9 M, metrobüs 1,5 M, köy okulu 1,5 M, hamam 2,6 M); anıtlar düşük (Sümela 53 B, Yerebatan 47 B). Yeni: kervansaray 181 B, mezar→kale 112 B.
10. **Kopyalamayacağız:** "Bir X nasıl Y'ye dönüşür?" başlık kalıbı ve işledikleri konular onların.

## Bizdeki fark ve kapatma planı
- Kitimiz (kit3d.py) ışık, malzeme, kesit, kamera tarafında hazır. **Eksik olan: hazır varlıklar + rigli insanlar + HDRI gökyüzü + fotoğraf dokuları.**
- Bulut sunucusu varlık sitelerine (Poly Haven, Quaternius, Kenney) erişemiyor. Çözüm: **kullanıcı PC'de bir kez indirir, seçilmiş küçük bir paketi GitHub'a (`varliklar/`) yükler**; hem PC hem bulut aynı dosyaları kullanır.
- Önerilen ücretsiz (CC0, ticari kullanım serbest) kaynaklar:
  - Quaternius – Ultimate Animated Character Pack / Modular Characters (rigli, yürüme-koşma-oturma-el sallama animasyonlu insanlar)
  - Kenney – City Kit, Car Kit, Furniture Kit, Nature Kit (araba, bina parçası, mobilya, ağaç)
  - Poly Haven – HDRI gökyüzü (bulutlu gündüz, kış, gün batımı) + fotoğraf dokuları (tuğla, taş, asfalt, kum, kar)
  - (İsteğe bağlı) Mixamo – Adobe hesabıyla daha gerçekçi insan + hareket
- kit3d.py'ye eklenecek: `ithal(dosya)` (GLB/FBX), `insan(tip, hareket)`, `hdri(dosya)`, `doku(ad)` (PBR), `su_kostik()`.
