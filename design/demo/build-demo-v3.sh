#!/usr/bin/env bash
# Rahnuma demo v3 — OSH-benchmark layout (1920x1080 frames), slow zoom, crossfades, original ambient score.
set -euo pipefail
FF=/home/cosmicnoob/.hermes/tools/ffmpeg-9.0.1-linux-x64/bin/ffmpeg
DIR="$(cd "$(dirname "$0")" && pwd)"
OUT="$DIR/rahnuma-demo-v3.mp4"
TMP="$DIR/.build3"; mkdir -p "$TMP"

# --- original ambient score: slow Am–F–C–G progression, layered soft tones ---
# Each chord 11s, overlapping swells; low-passed, gentle tremolo, fade in/out.
$FF -y -f lavfi -i "aevalsrc=0.10*sin(2*PI*110*t)+0.07*sin(2*PI*164.81*t)+0.05*sin(2*PI*220*t):s=44100:d=46" $TMP/c_am.wav 2>/dev/null
$FF -y -f lavfi -i "aevalsrc=0.10*sin(2*PI*87.31*t)+0.07*sin(2*PI*174.61*t)+0.05*sin(2*PI*261.63*t):s=44100:d=46" $TMP/c_f.wav 2>/dev/null
$FF -y -f lavfi -i "aevalsrc=0.10*sin(2*PI*130.81*t)+0.07*sin(2*PI*196.00*t)+0.05*sin(2*PI*261.63*t):s=44100:d=46" $TMP/c_c.wav 2>/dev/null
$FF -y -f lavfi -i "aevalsrc=0.10*sin(2*PI*98.00*t)+0.07*sin(2*PI*196.00*t)+0.05*sin(2*PI*293.66*t):s=44100:d=46" $TMP/c_g.wav 2>/dev/null

# crossfade chords into one 44s bed
$FF -y -i $TMP/c_am.wav -i $TMP/c_f.wav -i $TMP/c_c.wav -i $TMP/c_g.wav -filter_complex \
 "[0][1]acrossfade=d=4:c1=tri:c2=tri[a1];[a1][2]acrossfade=d=4:c1=tri:c2=tri[a2];[a2][3]acrossfade=d=4:c1=tri:c2=tri[a3];\
  [a3]lowpass=f=1200,tremolo=f=0.12:d=0.3,afade=t=in:st=0:d=4,afade=t=out:st=40:d=5,volume=0.85[a]" \
 -map "[a]" -c:a aac -b:a 160k $TMP/music.m4a 2>/dev/null

# --- segments: 1920x1080 frames, slow zoom, 8.6s each with fades ---
mk () {
  local img="$1" out="$2" dur="$3"
  $FF -y -loop 1 -t "$dur" -i "$img" \
    -vf "zoompan=z='min(1.05,1+0.0005*on)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps=30,format=yuv420p,fade=t=in:st=0:d=0.6,fade=t=out:st=$(python3 -c "print($dur-0.6)"):d=0.6" \
    -r 30 -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p "$TMP/$out.mp4" 2>/dev/null
}
mk "$DIR/osh/01.png" s1 8.6
mk "$DIR/osh/02.png" s2 9.6
mk "$DIR/osh/03.png" s3 9.6
mk "$DIR/osh/04.png" s4 8.6
mk "$DIR/osh/05.png" s5 8.6

printf "file '%s'\n" $TMP/s1.mp4 $TMP/s2.mp4 $TMP/s3.mp4 $TMP/s4.mp4 $TMP/s5.mp4 > $TMP/list.txt
$FF -y -f concat -safe 0 -i $TMP/list.txt -c copy $TMP/video.mp4 2>/dev/null

VD=$($FF -i $TMP/video.mp4 2>&1 | grep -oP 'Duration: \K[0-9:.]+' | head -1)
$FF -y -i $TMP/video.mp4 -i $TMP/music.m4a -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 160k -t 44 "$OUT" 2>/dev/null

echo "built $OUT (video $VD)"
$FF -i "$OUT" 2>&1 | grep -E "Duration|Stream" | sed 's/^ *//'
