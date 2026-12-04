#!/bin/bash
cd "$(dirname "$0")/proj2"
log() { echo "$1 $(date +%H:%M:%S)" >> ../pipeline_r2.log; }
run() { s=$(python3 ../rng.py "$2" "$3" "$4"); if [ "$s" != "-1" ]; then python3 "$1" "$2/f_" "$s" "$4" 1080 1920 5 --set "$5" --hull --toon --step 2 > "$6" 2>&1; fi; }
log start
mkdir -p ../frames_r2
run scene_ronaldo2.py ../frames_r2 0 546 0 ../r2a.log
run scene_ronaldo2.py ../frames_r2 547 628 60 ../r2b.log
run scene_ronaldo2.py ../frames_r2 629 821 120 ../r2c.log
log rendered
python3 compose_r2.py /home/user/Www/videos/pov_ronaldo_v2.mp4 > ../cr2.log 2>&1; log composed
touch ../pipeline_r2.done
