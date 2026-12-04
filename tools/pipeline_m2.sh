#!/bin/bash
cd "$(dirname "$0")/proj2"
log() { echo "$1 $(date +%H:%M:%S)" >> ../pipeline_m2.log; }
run() { s=$(python3 ../rng.py "$2" "$3" "$4"); if [ "$s" != "-1" ]; then python3 "$1" "$2/f_" "$s" "$4" 1080 1920 5 --set "$5" --hull --toon --step 2 > "$6" 2>&1; fi; }
log start
mkdir -p ../frames_m2
run scene_messi2.py ../frames_m2 0 553 0 ../m2a.log
run scene_messi2.py ../frames_m2 554 645 60 ../m2b.log
run scene_messi2.py ../frames_m2 646 840 120 ../m2c.log
log rendered
python3 compose_m2.py /home/user/Www/videos/pov_messi_v2.mp4 > ../cm2.log 2>&1; log composed
touch ../pipeline_m2.done
