#!/bin/bash
# InfoBox tarzı video üretim hattı – tek komutla adımlar (token tasarrufu: her adım için ayrı ayrı kod yazma).
# Kullanım (çalışma klasöründe):
#   pipeline.sh hazirla            # motor dosyalarını + fontları kopyala, faster-whisper kur
#   pipeline.sh ses                # eleven_orig.mp3 -> EQ -> whisper -> timing.json (script.py gerekli)
#   pipeline.sh pafta 1 5 9 ...    # renderXX.py ile test kareleri -> sheet*.png (RENDER=renderXX.py)
#   pipeline.sh render             # 4 paralel parça + birleştirme -> v.mp4
#   pipeline.sh son cikti.mp4 "Başlık" [vurgu_kelimesi ...]   # müzik/sfx + loudnorm + mux + künye
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"; HM="$HERE/../harita-motoru"
RENDER="${RENDER:-$(ls render*.py 2>/dev/null | grep -v '^render\.py$' | sort | tail -1)}"
case "$1" in
  hazirla)
    for f in anton.ttf caveat.ttf mont700.ttf mont900.ttf brand.py build_timing_words.py render.py isaret.png words.py voice_eq.txt countries50.json kapak_ortak.py; do
      [ -f "$f" ] || cp "$HM/$f" . ; done
    cp "$HERE"/{ib.py,audio.py,ln2.py} .
    python3 -c "import faster_whisper" 2>/dev/null || pip install -q faster-whisper 2>&1 | tail -1
    echo "hazır" ;;
  ses)
    ffmpeg -y -loglevel error -i eleven_orig.mp3 -af "$(cat voice_eq.txt)" -ar 44100 eleven.mp3
    python3 words.py eleven.mp3 small | tail -1 | cut -c1-200
    python3 build_timing_words.py ;;
  pafta)
    shift; python3 "$RENDER" sheet "$@"; ls sheet*.png ;;
  render)
    N=$(python3 -c "import json;print(int(json.load(open('timing.json'))['total']*30))")
    for i in 0 1 2 3; do python3 "$RENDER" chunk $((N*i/4)) $((N*(i+1)/4)) part$i.mp4 > part$i.log 2>&1 & done; wait
    cat part*.log; printf "file part0.mp4\nfile part1.mp4\nfile part2.mp4\nfile part3.mp4\n" > list.txt
    ffmpeg -y -loglevel error -f concat -i list.txt -c copy v.mp4; echo "v.mp4 $(ffprobe -v error -show_entries format=duration -of csv=p=0 v.mp4) sn" ;;
  son)
    OUT="$2"; TITLE="$3"; shift 3
    python3 audio.py "$@" | tail -1; python3 ln2.py mix_raw.wav mix.wav -2.2
    ffmpeg -y -loglevel error -i v.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest av.mp4
    python3 -c "import brand,sys; brand.stamp_metadata('av.mp4', sys.argv[1], sys.argv[2])" "$OUT" "$TITLE"
    ffmpeg -hide_banner -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):" ; ls -la "$OUT" ;;
  *) sed -n 2,9p "$0" ;;
esac
