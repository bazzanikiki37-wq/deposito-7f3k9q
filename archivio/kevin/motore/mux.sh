mkdir -p out
i=0; for n in k1_7c41e9 k2_b05d38 k3_e92f6a; do i=$((i+1)); [ -n "$1" ] && [ "$1" != "$i" ] && continue
ffmpeg -v error -nostats -y -framerate 30 -i fr_ep$i/%05d.jpg -i ep$i.wav -af "volume=2.6dB,alimiter=limit=0.85:level=false" -c:v libx264 -preset medium -crf 19 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -vf "scale=in_range=full:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -movflags +faststart -shortest out/$n.mp4; done
