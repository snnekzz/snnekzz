# Bilinmeyenin Peşinde – Proje talimatları

Kullanıcıyla her zaman Türkçe konuş.

## Kalite rehberleri (öncelik sırasıyla)
0. **KANAL_KONSEPTLERI.md**: kanalın kalıcı içerik ve üretim kimliği (5 konsept, anlatım kimliği, teslim standardı). INFOBOXTR_KALITE_REHBERI.md ile BİRLİKTE esas alınır.
1. **INFOBOXTR_KALITE_REHBERI.md**: ana yönetmenlik ve kalite kılavuzu. Video üretim kararları buna göre alınır. ÖNCE KALİTE, SONRA OTOMASYON.
2. **videolar/PROFESYONEL-KONTROL-LISTESI.md**: her videoda yayından önce geçilecek kontrol listesi.
3. **videolar/STIL-REHBERI.md**: görsel stil, renk, altyazı ve ses kuralları.
4. **videolar/YOL-HARITASI.md**: konu listesi, yayın kaydı, ölçümler.

## Konsept sırası (kullanıcı kuralı: her konseptten birer video, sırayla)
Sıra: 1 Nasıl çalışır? → 2 Nasıl yapıldı? → 3 Ya olmasaydı? → 4 Ya gerçekleşseydi? → 5 Sen olsaydın nasıl çözerdin? → başa dön.
Her video bitince kullanıcıya **"Sıradaki konseptimiz: …"** diye hatırlat. Kayıt:
| Video | Konsept |
|---|---|
| 15 Kız Kulesi | 2 |
| 16 Sümela | 2 |
| 17 Yerebatan | 2 |
| 18 Boğaz Köprüsü olmasaydı | 3 |
| 19 Dünya dursaydı | 4 |
| 20 Haliç zinciri | 5 |
| 21 Kombi | 1 |
| 22 Mona Lisa | 2 |
| 23 Soyadı Kanunu | 3 |
| 24 Galata Kulesi (Sıfırdan Sen Yap) | 2+5 (ara video, sıra değişmedi) |
| **Sıradaki** | **4 – Ya gerçekleşseydi?** |

## Değişmez kurallar
- Seslendirme ya da başka bir API kredisi harcamadan önce maliyeti bildir ve kullanıcının onayını al.
- API anahtarlarını ekrana yazdırma ve dosyaya kaydetme.
- Sessiz önizlemeyi nihai video gibi sunma. Başarısız bir üretimi başarılı diye raporlama.
- Mevcut dosyaları incelemeden üzerlerine yazma. Kullanıcının bilgisayarındaki çalışan sistemleri (D:\AI-Studio, D:\OpenMontage) koru.
- Referans kanalların içeriğini birebir kopyalama.
- **Kesinlik kuralı:** Seslendirme metninde "muhtemelen, büyük ihtimalle, olabilir, sanılıyor" gibi kesin olmayan ifadeler kullanılmaz. Her bilgi en az iki bağımsız güvenilir kaynakla teyit edilir ve net cümleyle söylenir. Teyit edilemeyen bilgi metne hiç girmez (tahmin, kesin bilgi gibi de yazılmaz). Kaynaklar çelişiyorsa çelişen ayrıntı (ör. kesin yıl, kişi) atlanır, ortak kısım söylenir. Konu seçerken yapım yöntemi/olayı belgelenmiş konular tercih edilir.
- **Varsayım yok (kullanıcı isteği 07.12):** Metinde "olmasaydı/olurdu" türü varsayım bölümü yazma; "Ya olmasaydı?" konularında da gerçek tarihî/bilimsel durumu anlat.
- **Sürekli değişen animasyon (kullanıcı isteği):** Her 2–3 saniyede yeni bir görsel olay/sahne; aynı kareyi uzun tutma. Senaryoya saniye saniye çekim listesi ekle.

- **Kapak güvenli alanı (kanal ızgarasında kesilme):** Başlık yazısı y 240–900, alt bilgi/şerit en geç y 1520 (1080×1920). Üst 200 px ve alt 400 px'e yazı koyma; sağ üst köşe (menü) boş. Şablon: `videolar/kapak-guvenli-alan.png`.

## Token tasarrufu (zorunlu)
- Yeni videoda `videolar/uretim-araclari/infobox/` kullan: `pipeline.sh` adımları + `ib.py` + `sablon_render.py`. Ortak kodu yeniden yazma, yalnızca sahne kodunu yaz.
- Büyük dosyaları baştan sona okuma (eski render*.py, transkript). Gerekirse `grep -n` ile ilgili satırı bul.
- Kare kontrolü: `pipeline.sh pafta ...` ile tek paftada 9 kare. Tek tek kare okuma.
- Render/ses gibi uzun işleri arka planda çalıştır, bitince tek bildirimle devam et; ara ara yoklama yapma.
- 3D küre gereken videolarda `infobox/globe3d.py` (ışın izlemeli Dünya küresi) kullan.
- Teknikler: `videolar/INFOBOX-TEKNIKLERI.md` (HUD, ortada tek kelime altyazı, karakter, kapak kalıbı, konu listesi).

## Mevcut üretim hattı (bulut)
Harita motoru: `videolar/uretim-araclari/harita-motoru/`. İş akışı:
1. Ses: EQ, ardından iki geçişli loudnorm (ln2.py, TP -2.2).
2. Zamanlama: whisper kelime zamanlaması (words.py), ardından build_timing_words.py.
3. Render: PIL ile, paralel parçalar hâlinde.
4. Birleştirme: ffmpeg concat, ardından brand.stamp_metadata.
5. Son: kapaklar ve paylasim-bilgileri.md.

3D (Blender/EEVEE) üretimi kullanıcının kendi bilgisayarında yapılır: GTX 1050 Ti, Blender 4.5 LTS.
