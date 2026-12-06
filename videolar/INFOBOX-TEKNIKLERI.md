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
