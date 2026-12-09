# infobox/ – tek komutlu üretim hattı (token tasarrufu)

| Dosya | İş |
|---|---|
| `ib.py` | Ortak kütüphane: easing, `cue()`, kamera (`ib.K`, `V`), `tex_bg`, `label/sign/hand/badge`, `caption_top`, **`caption_mid`** (tek kelime), **`hud`** (yapım çubuğu), `glow`, `finish()`, `main()` |
| `sablon_render.py` | Yeni video şablonu: yalnızca sahne kodu yazılır (`kisi()` karakter, `tag()` turuncu etiket) |
| `audio.py` | Genel müzik + geçiş + vurgu sesi; sahneleri timing.json'dan alır, düzenleme gerekmez |
| `pipeline.sh` | `hazirla` · `ses` · `pafta` · `render` · `son` |

Akış (çalışma klasörü örn. /tmp/is/c_17):
```
pipeline.sh hazirla
# script.py yaz, eleven_orig.mp3 indir
pipeline.sh ses
cp sablon_render.py render19.py   # sahneleri yaz
pipeline.sh pafta 1 5 9 13 ...    # tek resimde 9 kare → hızlı kontrol
pipeline.sh render
pipeline.sh son video.mp4 "Başlık" vurgu1 vurgu2
```
