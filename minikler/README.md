# Minikler — Pixar tarzı çocuk animasyon serisi (çalışma dosyası)

> İsimler geçici: **Ela** (kız) ve **Can** (erkek). Değiştirmek için bu dosyayı güncelleyin.

## Karakter kartları
Referans görseller: `karakterler/kiz.png`, `karakterler/erkek.png` (tam boy, düz arka plan — Kling Element için ideal).

**Ela** — yaklaşık 2-3 yaş, kıvırcık kestane saç, iki yanda pembe fiyonklu toplu saç, kocaman kahverengi gözler,
pembe bahçıvan tulum (önde cep, iki düğme), krem üzerine pembe puantiyeli kısa kollu tişört, mor-beyaz spor ayakkabı.
Kişilik: planı yapan, kendinden emin, biraz yaramaz.

**Can** — yaklaşık 2-3 yaş, dağınık kıvırcık kestane saç, kocaman kahverengi gözler, sarı bahçıvan tulum,
mavi tişört, kırmızı-beyaz spor ayakkabı. Kişilik: meraklı, her şeye bir tuşla basan, sonuçlara hep şaşıran.

**Sabit görsel dil (her komutta):**
`Pixar-style 3D animated film, soft cinematic lighting, shallow depth of field, warm cozy home, vertical 9:16`

**Kling karakter tanımları (İngilizce, her sahnede aynen):**
- ELA: `a 2-year-old toddler girl with curly auburn-brown hair in two pigtails with pink bows, big brown eyes, rosy cheeks, pink denim overalls with a front pocket, cream t-shirt with pink polka dots, purple sneakers`
- CAN: `a 2-year-old toddler boy with messy curly brown hair, big brown eyes, rosy cheeks, yellow overalls with a front pocket, blue t-shirt, red sneakers`

## Format
- 30-45 sn, dikey 9:16, 6-8 çekim × 5 sn
- **Diyalog yok** (sadece kıkırdama, "oo!", "hıı!" gibi bebek sesleri + müzik + efektler) → dil bağımsız, tüm dünyada izlenebilir, seslendirme maliyeti yok
- Her bölüm: 1 sn kanca → yaramazlık büyür → kaos → komik son (anne/kedi/beklenmedik twist)

## Bölüm 1 — "Köpük Felaketi" (~40 sn)
| # | Süre | Çekim | Kling komutu (görsel → video) |
|---|------|-------|-------------------------------|
| 1 | 5 sn | Kanca: Ela ve Can banyo kapısından içeri sinsice bakıyor, ellerinde dev köpük banyosu şişesi | ELA and CAN peeking mischievously around a bathroom door, CAN hugging a giant bottle of bubble bath, ELA putting a finger to her lips "shh", warm evening light |
| 2 | 5 sn | Ela küveti işaret ediyor, Can şişenin tamamını küvete boşaltıyor | close-up, CAN pouring the whole giant bottle of bubble bath into a running bathtub, ELA nodding seriously, glugging liquid, steam |
| 3 | 5 sn | Köpük kabarıyor, ikisi kıkırdıyor | foam rising fast from the bathtub, ELA and CAN giggling and clapping, bubbles floating in the air |
| 4 | 5 sn | Köpük küvetten taşıyor, yere yayılıyor | wide shot, a huge wave of white foam overflowing the bathtub and spreading across the bathroom floor, the toddlers' eyes go wide |
| 5 | 5 sn | Koridorda köpük dalgası, ikisi köpük "kayak" yapıyor | the hallway filling with foam like snow, ELA and CAN sliding happily on the foam, laughing |
| 6 | 5 sn | Kedi köpükten kafasıyla çıkıyor, şaşkın | a fluffy orange cat popping its head out of the foam with a foam beard, shocked expression |
| 7 | 5 sn | Annenin ayakları kapıda belirir, köpük bir anda durur | low angle, a mother's slippers stepping into the doorway, foam stops, ELA and CAN freeze with innocent smiles |
| 8 | 5 sn | Son: ikisi aynı anda şişeyi kediye uzatıyor, kedi şaşkın | ELA and CAN both pointing at the cat and holding out the empty bottle toward it, the cat blinks, comedic ending |

**Ses:** neşeli pizzicato müzik + köpük, su, kayma, kedi miyavı, kıkırdama efektleri (ElevenLabs Sound Effects).
**Kapak metni:** "ŞİŞENİN HEPSİNİ DÖKTÜLER 😱" (kapak görselinde emoji kullanılabilir).

## Üretim hattı
1. Karakter görsellerini Kling'e yükle → **Element** oluştur (Ela, Can) → her çekimde aynı yüz/kıyafet
2. Her çekimin ilk karesi: `image_to_image` + Element (ucuz, beğenilmezse yeniden)
3. Hareket: `image_to_video` (Kling 3.0 Turbo / 4.0), 5 sn, 9:16
4. Ses: ElevenLabs efektler + müzik, -14 LUFS miks (Fatih projesindeki `mix.sh` yöntemi)
5. Kurgu: ffmpeg ile birleştirme, kapak yazısı, son kart

## Notlar
- YouTube'da çocuklara yönelik içerik **"çocuklara özel"** işaretlenmeli (yorumlar ve kişiselleştirilmiş reklam kapanır).
- Gerçekçi yapay zeka içeriği için YouTube'un "değiştirilmiş/sentetik içerik" beyanı açılmalı.
- Başka kanalların karakterleri/bölüm fikirleri kopyalanmaz; Ela & Can ve bölümler özgündür.
