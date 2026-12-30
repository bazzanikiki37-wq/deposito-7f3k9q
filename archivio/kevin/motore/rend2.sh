nome(){ case $1 in 1) echo k1_4d9a27;; 2) echo k2_c86e13;; 3) echo k3_71fb50;; 4) echo k4_a2e8c4;; 5) echo k5_5b30d9;; 6) echo k6_e417a6;; 7) echo k7_93cd2f;; esac; }
for i in 1 4 2 5 6 7 3; do rm -rf fr_ep$i; for m in 0 1 2 3; do node r.js ep$i full $m 4 & done; wait
n=$(nome $i); ffmpeg -v error -nostats -y -framerate 30 -i fr_ep$i/%05d.jpg -i ep$i.wav -af "volume=2.6dB,alimiter=limit=0.85:level=false" -c:v libx264 -preset medium -crf 19 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -vf "scale=in_range=full:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -movflags +faststart -shortest out2/tmp_$n.mp4 && mv out2/tmp_$n.mp4 out2/$n.mp4
echo FATTO $i $n $(ls fr_ep$i | wc -l); done
