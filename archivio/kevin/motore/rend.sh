for e in ep1 ep2 ep3; do rm -rf fr_$e; for m in 0 1 2 3; do node r.js $e full $m 4 & done; wait; echo $e $(ls fr_$e | wc -l); done
