# 3D kit – bilgisayarda kurulum (Blender 4.5 LTS, Windows)

## 1. Dosyaları al
Bu klasörü (`videolar/uretim-araclari/blender-kit/`) bilgisayarına kopyala. Örnek: `D:\BilinmeyeninPesinde\blender-kit\`
(D:\AI-Studio ve D:\OpenMontage klasörlerine dokunma, ayrı klasör kullan.)

## 2. Demoyu çalıştır
- `demo_calistir.bat` dosyasına çift tıkla.
- Blender başka bir yerdeyse .bat içindeki `BLENDER=` satırındaki yolu düzelt.
- Blender arka planda açılır, 150 kare (5 sn) render eder: `render\demo.mp4`.
- GTX 1050 Ti + EEVEE ile kare başına birkaç saniye beklenir. Süreyi ölçüp bana yaz.

## 3. Blender içinden görmek istersen
Blender → Scripting sekmesi → `demo_sahne.py` dosyasını aç → Run Script. Sahne kurulur; viewport'ta kamerayla (Numpad 0) bakabilirsin.

## Dosyalar
| Dosya | Görev |
|---|---|
| `kit3d.py` | Ortak kit: malzemeler (sıva, kesme taş, kiremit, çim, deniz, ışık, röntgen), altın saat ışığı, ev (normal/kesit + iç ışık), ağaç, gemi, karakter, inşa animasyonları (yükselme, düşme, yürüme), alan derinlikli kamera, MP4 çıktısı |
| `demo_sahne.py` | Kitin örnek sahnesi |
| `demo_calistir.bat` | Tek tıkla render |

## Bulutta önizleme (Claude tarafı)
`python demo_sahne.py -- cycles onizleme` → 3 test karesi (yarım çözünürlük, Cycles CPU).
