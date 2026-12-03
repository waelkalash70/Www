#!/bin/bash
cd "$(dirname "$0")/proj2"
L=../pipeline.log
run() { # scene frames_dir start end set log
  s=$(python3 ../rng.py "$2" "$3" "$4")
  if [ "$s" != "-1" ]; then python3 "$1" "$2/f_" "$s" "$4" 540 960 8 --set "$5" --hull --step 2 > "$6" 2>&1; fi
}
echo "start $(date +%T)" >> $L
run scene_ronaldo.py ../frames_r 0 546 0 ../r1.log
run scene_ronaldo.py ../frames_r 547 628 60 ../r2.log
run scene_ronaldo.py ../frames_r 629 821 120 ../r3.log
echo "ronaldo rendered $(date +%T)" >> $L
[ -f /home/user/Www/videos/pov_ronaldo.mp4 ] || { python3 compose_r.py /home/user/Www/videos/pov_ronaldo.mp4 >> $L 2>&1 && echo "ronaldo composed $(date +%T)" >> $L; }
run scene_messi.py ../frames_m 0 553 0 ../m1.log
run scene_messi.py ../frames_m 554 645 60 ../m2.log
run scene_messi.py ../frames_m 646 840 120 ../m3.log
echo "messi rendered $(date +%T)" >> $L
python3 compose_m.py /home/user/Www/videos/pov_messi.mp4 >> $L 2>&1 && echo "messi composed $(date +%T)" >> $L
touch ../pipeline.done
