for m in 0 1 2 3; do node r.js $1 prev $m 4 & done; wait; ffmpeg -v error -y -pattern_type glob -i "pv/$1_*.jpg" -vf "scale=200:-2,tile=14x4" -frames:v 1 pv_$1.jpg
