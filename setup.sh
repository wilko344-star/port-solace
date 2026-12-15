#!/bin/sh
# Rebuild the working folder /home/claude/ep from the staged automation folder.
# Usage: sh setup.sh /mnt/user-data/uploads/soalce/automation
set -e
REPO=${1:-$(cd "$(dirname "$0")" && pwd)}
pip install --break-system-packages -q cairocffi kokoro-onnx soundfile opencv-python-headless scipy
mkdir -p /home/claude/models /home/claude/ep
cd /home/claude/models
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -f "$f" ] || curl -sSL -o "$f" "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f"
done
fc-list | grep -qi anton || { mkdir -p ~/.fonts && cp "$REPO/fonts/Anton-Regular.ttf" ~/.fonts/ && fc-cache -f >/dev/null; }
cp "$REPO"/engine/*.py "$REPO"/episodes/*.py "$REPO"/episodes/*.json /home/claude/ep/
cd /home/claude/ep && rm -rf /tmp/aud && mkdir -p /tmp/aud && unzip -q -o "$REPO/episodes/audio.zip" -d /tmp/aud
python3 -c "
import glob, os, soundfile as sf
for f in glob.glob('/tmp/aud/*.flac'):
    a, sr = sf.read(f); sf.write('/home/claude/ep/' + os.path.basename(f)[:-5] + '.wav', a, sr)
"
echo "setup done"
