#!/bin/bash
# KI-generiert (Claude Sonnet 5.5, 2026-11-30), Entwurf. Auftrag 2026-11-30_sonnet_zerlegung_BT-710_abschluss.
# Zeitraffer: graph_N, ebene_N (N=0..3) je 1,2 s, Überblendung 0,3 s, am Ende explosion_quadrat 2,5 s. 1080x1080 H.264 + GIF 720 breit. Aufruf: bash pm/zerlegung/zeitraffer.sh
cd /home/cae/hermes/batterie/pm/zerlegung/BT-710/bilder || exit 1
F=(graph_0 ebene_0 graph_1 ebene_1 graph_2 ebene_2 graph_3 ebene_3 explosion_quadrat); D=(1.2 1.2 1.2 1.2 1.2 1.2 1.2 1.2 2.5); T=0.3
IN=(); FC=""; for i in "${!F[@]}"; do IN+=(-loop 1 -t "$(echo "${D[$i]} + $T" | bc -l)" -i "${F[$i]}.png"); done
prev="[0:v]"; off=0
for i in $(seq 1 $((${#F[@]}-1))); do
  off=$(echo "$off + ${D[$((i-1))]}" | bc -l); out="[x$i]"
  FC+="$prev[$i:v]xfade=transition=fade:duration=$T:offset=$off$out;"; prev=$out
done
FC="${FC%;}"
ffmpeg -y -loglevel error "${IN[@]}" -filter_complex "$FC" -map "$prev" -r 25 -c:v libx264 -pix_fmt yuv420p -crf 18 zeitraffer.mp4 || exit 1
ffmpeg -y -loglevel error -i zeitraffer.mp4 -vf "fps=12,scale=720:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" zeitraffer.gif || exit 1
ls -l zeitraffer.mp4 zeitraffer.gif; ffprobe -v error -show_entries format=duration -of csv=p=0 zeitraffer.mp4
