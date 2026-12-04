#!/bin/bash
cd "$(dirname "$0")/proj2"
log() { echo "$1 $(date +%H:%M:%S)" >> ../pipeline_h.log; }
run() { s=$(python3 ../rng.py "$2" "$3" "$4"); if [ "$s" != "-1" ]; then python3 "$1" "$2/f_" "$s" "$4" 1080 1920 5 --set "$5" --hull --toon --step 2 > "$6" 2>&1; fi; }
log wait
while [ ! -f ../pipeline_x.done ]; do sleep 20; done
log start
mkdir -p ../frames_h
run scene_hund.py ../frames_h 0 836 0 ../ha.log
log rendered
python3 compose_viral.py cfg_hund.py /home/user/Www/videos/pov_hund.mp4 > ../ch.log 2>&1; log composed
touch ../pipeline_h.done
