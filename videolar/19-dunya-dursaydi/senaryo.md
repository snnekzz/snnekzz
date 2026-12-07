# Dünya'nın Dönüşü Aniden Dursaydı Ne Olurdu? – Konsept 4 (Ya gerçekleşseydi?)
Kesinlik: fizik verileri ≥2 kaynakla teyitli; senaryo olduğu açıkça söyleniyor. Ses: Harita seslendirme.

## Metin (~185 kelime)
1. Şu an yerinde oturuyorsun, değil mi? Aslında İstanbul'da saatte yaklaşık bin iki yüz altmış kilometre hızla doğuya gidiyorsun. Çünkü Dünya dönüyor. Ekvatorda bu hız, saatte bin altı yüz yetmiş kilometre.
2. Peki Dünya bir anda dursaydı? Bu bir senaryo, ama fizik kuralları gerçek.
3. Dünya durur, sen durmazsın. Yere bağlı olmayan her şey, insanlar, arabalar, ağaçlar, doğuya doğru savrulmaya devam eder. Yolcu uçağından hızlı.
4. Hava da durmaz. Ekvatorda rüzgâr saatte bin altı yüz yetmiş kilometreye ulaşır. Bugüne kadar ölçülmüş en güçlü rüzgârın dört katından fazla.
5. Okyanuslar da doğuya doğru yürür ve kıyılara dev dalgalar çarpar.
6. Dünya hiç dönmeden kalırsa? Altı ay gündüz, altı ay gece.
7. Bir de sürpriz: Dünya döndüğü için ekvator şişkin. Dönüş dursa, sular kutuplara akar. Ekvatorda dev bir kıta, kutuplarda iki okyanus oluşur. Avrupa'nın büyük kısmı kuzey okyanusunun altında kalır.
8. Neyse ki bilim insanları Dünya'nın bir anda durmasını beklemiyor. Yani sen şu an da, fark etmeden, saatte bin iki yüz altmış kilometreyle yoluna devam ediyorsun.

## Görsel plan – "daha 3 boyutlu, daha çok animasyon"
- **Gerçek 3D küre motoru (numpy ışın izleme):** dokulu Dünya küresi, güneş ışığı + gölge (gece-gündüz çizgisi), okyanusta parlama, atmosfer halesi, bulut katmanı, serbest kamera (yaklaş/uzaklaş/eğim).
- Kanca: küre dönüyor, İstanbul'da "SEN" iğnesi + hız sayacı 1.260 km/s, doğuya ok; ekvator halkası parlıyor "1.670 km/s".
- "Dursaydı": dönüş aniden durur, ekran sarsılır, kırmızı flaş.
- **2.5D perspektif sokak:** derinlikli zemin ızgarası, iki yüzü görünen 3D kutu binalar, insanlar/arabalar/ağaçlar hız çizgileriyle doğuya uçar (paralaks). "Uçak: 900 km/s" ile yarış.
- Rüzgâr: kürenin üzerinde doğuya akan rüzgâr çizgileri (3D yüzeyde parçacıklar), "408 km/s rekor ×4".
- Okyanus: kıyılara çarpan dalga cepheleri kürede ilerler.
- Gece-gündüz: güneş etrafında yörünge (perspektifte elips), Dünya aynı yüzünü gösterir, "6 AY GÜNDÜZ / 6 AY GECE".
- Şişkinlik: küre abartılı şişkinlikten düz küreye, sular kutuplara kayar, ekvatorda kıta bandı (temsilî, Esri modeli), Avrupa sular altında.
- Final: küre yeniden dönüyor, İstanbul iğnesi, sayaç → döngü.

## Teyit
| Bilgi | Kaynak |
|---|---|
| Ekvatorda yüzey hızı ~1.670 km/s | weatherzone, WorldAtlas (1.037 mph), Smithsonian |
| İstanbul (~41° K) ≈ 1.670 × cos41° ≈ 1.260 km/s | hesap (yukarıdaki hızdan) |
| Ani duruşta atmosfer/okyanus/sabitlenmemiş her şey doğuya hareketini sürdürür | Smithsonian (howthingsfly), weatherzone, IFLScience |
| Ölçülen en güçlü rüzgâr hamlesi 408 km/s (Barrow Adası, 1996, WMO) → 1.670/408 ≈ 4,1 | WMO, BoM, Guinness, The Weather Network |
| Tam duruşta yarım yıl gündüz, yarım yıl gece | Smithsonian, Astronomy.com |
| Dönüş durursa sular kutuplara göçer, ekvatorda dev kıta + iki kutup okyanusu; Avrupa'nın büyük kısmı kuzey okyanusu altında | Esri ArcUser (Fraczek), IFLScience |
| Dünya'nın bir anda durması beklenmiyor | IFLScience, Smithsonian, Astronomy.com |
Not: Esri modeli yavaş duruşu modelliyor. Metinde "dönüş dursa" deniyor, "aniden" denmiyor.
