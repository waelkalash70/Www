#!/bin/bash
cd "$(dirname "$0")/proj2"
log() { echo "$1 $(date +%H:%M:%S)" >> ../pipeline_x.log; }
run() { s=$(python3 ../rng.py "$2" "$3" "$4"); if [ "$s" != "-1" ]; then python3 "$1" "$2/f_" "$s" "$4" 1080 1920 5 --set "$5" --hull --toon --step 2 > "$6" 2>&1; fi; }
log start
mkdir -p ../frames_x
run scene_xmas.py ../frames_x 0 102 60 ../xa.log
run scene_xmas.py ../frames_x 104 976 0 ../xb.log
log rendered
python3 compose_viral.py cfg_xmas.py /home/user/Www/videos/pov_weihnachtsmann.mp4 > ../cx.log 2>&1; log composed
touch ../pipeline_x.done
