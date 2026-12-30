nome(){ case $1 in 8) echo k8_2fd7b1;; 9) echo k9_b94e60;; 10) echo k10_6c13fa;; 11) echo k11_d805e7;; 12) echo k12_3ea94c;; esac; }
for i in 8 9 10 11 12; do rm -rf fr_ep$i; for m in 0 1 2 3; do node r.js ep$i full $m 4 & done; wait
n=$(nome $i); ffmpeg -v error -nostats -y -framerate 30 -i fr_ep$i/%05d.jpg -i ep$i.wav -af "volume=2.6dB,alimiter=limit=0.85:level=false" -c:v libx264 -preset medium -crf 19 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -vf "scale=in_range=full:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -movflags +faststart -shortest out2/tmp_$n.mp4 && mv out2/tmp_$n.mp4 out2/$n.mp4
echo FATTO $i $n $(ls fr_ep$i | wc -l); done
