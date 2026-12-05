#!/usr/bin/env bash
# Rahnuma demo v2 builder — zoompan motion, crossfade-ish fades, ambient music, captions.
set -euo pipefail
FF=/home/cosmicnoob/.hermes/tools/ffmpeg-9.0.1-linux-x64/bin/ffmpeg
FFPROBE=/home/cosmicnoob/.hermes/tools/ffmpeg-9.0.1-linux-x64/bin/ffprobe
DIR="$(cd "$(dirname "$0")" && pwd)"
FR="$DIR/frames"
OUT="$DIR/rahnuma-demo-v2.mp4"
FONT="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
TMP="$DIR/.build"; mkdir -p "$TMP"
DUR=4.2

# 1) ambient music: slow A-major pad with gentle swell, 60s
$FF -y -f lavfi -i "aevalsrc=0.12*sin(2*PI*110*t)+0.09*sin(2*PI*164.81*t)+0.07*sin(2*PI*220*t)+0.05*sin(2*PI*277.18*t)+0.04*sin(2*PI*329.63*t):s=44100:d=62" \
  -af "lowpass=f=900,tremolo=f=0.15:d=0.35,afade=t=in:st=0:d=3,afade=t=out:st=58:d=4,volume=0.7" \
  -c:a aac -b:a 128k "$TMP/music.m4a" 2>/dev/null

# 2) per-frame segments with slow zoom + caption
build_seg () {
  local img="$1" cap="$2" out="$3"
  $FF -y -loop 1 -t $DUR -i "$img" \
    -vf "scale=780:1700,zoompan=z='min(1.06,1+0.0006*on)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=780x1700:fps=24,format=yuv420p,drawtext=fontfile=$FONT:text='$cap':fontcolor=white@0.92:fontsize=26:x=(w-text_w)/2:y=h-140:box=1:boxcolor=black@0.55:boxborderw=14,fade=t=in:st=0:d=0.45,fade=t=out:st=3.75:d=0.45" \
    -r 24 -c:v libx264 -preset fast -crf 20 -pix_fmt yuv420p "$out" 2>/dev/null
}
build_seg "$FR/00-lock.png"       "Your PIN. Your phone. Nothing else."           "$TMP/00.mp4"
build_seg "$FR/01-dashboard.png"  "START HERE — no account, no cloud"            "$TMP/01.mp4"
build_seg "$FR/02-portfolio.png"  "Your ledger — on this device"                 "$TMP/02.mp4"
build_seg "$FR/03-command.png"    "Local + global, one quiet strip"              "$TMP/03.mp4"
build_seg "$FR/04-budget.png"     "Budget + expenses, same mirror"               "$TMP/04.mp4"
build_seg "$FR/05-settings.png"   "Keys and privacy — under your thumb"          "$TMP/05.mp4"
build_seg "$FR/06-more.png"       "More — everything else"                   "$TMP/06.mp4"
build_seg "$FR/07-costs.png"      "PKR 0 — and what the seats charge"            "$TMP/07.mp4"
build_seg "$FR/08-calculators.png" "Arithmetic, never advice"                    "$TMP/08.mp4"

# 3) concat
printf "file '%s'\n" $TMP/00.mp4 $TMP/01.mp4 $TMP/02.mp4 $TMP/03.mp4 $TMP/04.mp4 $TMP/05.mp4 $TMP/06.mp4 $TMP/07.mp4 $TMP/08.mp4 > "$TMP/list.txt"
$FF -y -f concat -safe 0 -i "$TMP/list.txt" -c copy "$TMP/video.mp4" 2>/dev/null

# 4) mux music
$FF -y -i "$TMP/video.mp4" -i "$TMP/music.m4a" -c:v copy -c:a aac -b:a 128k -shortest -fflags +shortest -max_interleave_delta 100M "$OUT" 2>/dev/null

$FFPROBE -v error -show_entries format=duration,size -show_entries stream=codec_type,width,height -of default=noprint_wrappers=1 "$OUT"
echo "OUT: $OUT"
