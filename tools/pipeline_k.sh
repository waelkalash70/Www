#!/bin/bash
cd "$(dirname "$0")/proj2"
log() { echo "$1 $(date +%H:%M:%S)" >> ../pipeline_k.log; }
run() { s=$(python3 ../rng.py "$2" "$3" "$4"); if [ "$s" != "-1" ]; then python3 "$1" "$2/f_" "$s" "$4" 1080 1920 5 --set "$5" --hull --toon --step 2 > "$6" 2>&1; fi; }
log start
mkdir -p ../frames_k
run scene_katze.py ../frames_k 0 946 0 ../ka.log
log rendered
python3 compose_viral.py cfg_katze.py /home/user/Www/videos/pov_katze.mp4 > ../ck.log 2>&1; log composed
touch ../pipeline_k.done
