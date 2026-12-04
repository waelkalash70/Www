#!/bin/bash
cd "$(dirname "$0")/proj2"
log() { echo "$1 $(date +%H:%M:%S)" >> ../pipeline_ta.log; }
run() { s=$(python3 ../rng.py "$2" "$3" "$4"); if [ "$s" != "-1" ]; then python3 "$1" "$2/f_" "$s" "$4" 1080 1920 5 --set "$5" --hull --toon --step 2 > "$6" 2>&1; fi; }
log start
mkdir -p ../frames_ta
run scene_town_phone.py ../frames_ta 0 352 0 ../taa.log
log rendered
touch ../pipeline_ta.done
