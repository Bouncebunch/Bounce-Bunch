#!/bin/bash
# make.sh : builds the episode in this folder into out.mp4 in the repo root. About 5 minutes.
set -e
cd "$(dirname "$0")"
pip install -q --break-system-packages numpy cairocffi onnxruntime phonemizer-fork espeakng-loader playwright
python3 -m playwright install chromium >/dev/null
[ -d node_modules/three ] || npm install --silent
cp node_modules/three/build/three.module.min.js node_modules/three/examples/jsm/geometries/RoundedBoxGeometry.js .
[ -d voice/kokoro-int8-en-v0_19 ] || { mkdir -p voice; curl -sL https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/kokoro-int8-en-v0_19.tar.bz2 | tar xj -C voice; }
python3 tts.py
python3 film.py s 0 >/dev/null
N=$(python3 -c "import json;print(round(json.load(open('time.json'))['TOT']*30))"); H=$((N/2))
python3 film.py r 0 $H p0 & A=$!; python3 film.py r $H $N p1 & B=$!; wait $A; wait $B
python3 mix.py
printf "file p0.mp4\nfile p1.mp4\n" > l.txt
ffmpeg -y -loglevel error -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart -shortest ../../../out.mp4
echo "out.mp4 ready"
