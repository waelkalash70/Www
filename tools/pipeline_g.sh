#!/bin/bash
cd "$(dirname "$0")/proj2"
log() { echo "$1 $(date +%H:%M:%S)" >> ../pipeline_g.log; }
run() { s=$(python3 ../rng.py "$2" "$3" "$4"); if [ "$s" != "-1" ]; then python3 "$1" "$2/f_" "$s" "$4" 1080 1920 5 --set "$5" --hull --toon --step 2 > "$6" 2>&1; fi; }
log wait
while [ ! -f ../pipeline_h.done ]; do sleep 20; done
log start
mkdir -p ../frames_g
run scene_geld.py ../frames_g 0 260 0 ../ga.log
run scene_geld.py ../frames_g 262 334 60 ../gb.log
run scene_geld.py ../frames_g 336 804 120 ../gc.log
log rendered
python3 compose_viral.py cfg_geld.py /home/user/Www/videos/pov_geld.mp4 > ../cg.log 2>&1; log composed
touch ../pipeline_g.done
