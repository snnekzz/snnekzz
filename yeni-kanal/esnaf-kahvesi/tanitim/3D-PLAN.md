# Esnaf Kahvesi – Tanıtım videosunun 3D versiyonu (Kling 4.0 Omni-Ref)

Durum: 2D versiyon hazır (esnaf-kahvesi-tanitim.mp4). 3D için Kling kredisi gerekiyor (şu an 0).
Tahmini maliyet: 6 klip × ~6 sn ≈ 36 sn → ~360–550 kredi (10–15 kr/sn, birkaç deneme dahil).

## Yöntem
Her replik = 1 klip. Girdi: karakterin tek başına yakın plan görseli (image_1) + kendi ses dosyası (audio_1, ses/ klasöründe).
Kling ses girdisi 5–30 sn istiyor → 5 sn'den kısa sesler (2_bayram 4,5 sn, 6_riza 4,3 sn) sonuna sessizlik eklenerek 5 sn'ye tamamlanır.
Ayarlar: model kling-video-v4_0, aspect_ratio 9:16, enable_audio=false (kendi sesimiz), süre = ses süresi.

## Klipler
| # | Görsel (yakın plan üretilecek) | Ses | Prompt (Kling) |
|---|---|---|---|
| 1 | Rıza tepsiyle, kahvehane | ses/1_riza.mp3 | 图片1 character speaks the line in 音频1 with lip sync, deadpan face, slowly sets tea glass on table, subtle head movement, warm coffeehouse, static camera, 3D animated film style |
| 2 | Bayram, masaya eğilmiş | ses/2_bayram.mp3 | 图片1 butcher shouts proudly with lip sync to 音频1, thumps his chest on "O BENİM", tiny head turns red, slight camera shake |
| 3 | Selim, elinde ayna | ses/3_selim.mp3 | 图片1 barber leans toward camera whispering with lip sync to 音频1, raises eyebrows, giggles, fixes his hair |
| 4 | Hayri, eli kulağında | ses/4_hayri.mp3 | 图片1 old man with thick glasses speaks slowly with lip sync to 音频1, coughs, cups hand to ear at the end, confused |
| 5 | Nail, hesap makinesiyle | ses/5_nail.mp3 | 图片1 jeweller speaks fast and slyly with lip sync to 音频1, taps calculator, rubs fingers together on "ücretini" |
| 6 | Rıza + herkes masada (geniş) | ses/6_riza.mp3 | 图片1 teahouse owner speaks with lip sync to 音频1 deadpan, others at the table nod and raise tea glasses, slow camera pull-back |

## Gerekli yakın plan görselleri (ChatGPT/Gemini)
Her biri: "Vertical 9:16, exactly the uploaded coffeehouse, only [KARAKTER] in frame, medium close-up from chest up, looking at camera, mouth closed, empty space at the top, no text."
Sonra kurgu: render_t.py'deki altyazı/isim kartı/kapanış aynen üstüne eklenir.
