#!/bin/bash
cd "$(dirname "$0")/proj2"
log() { echo "$1 $(date +%H:%M:%S)" >> ../pipeline_tb.log; }
run() { s=$(python3 ../rng.py "$2" "$3" "$4"); if [ "$s" != "-1" ]; then python3 "$1" "$2/f_" "$s" "$4" 1080 1920 5 --set "$5" --hull --toon --step 2 > "$6" 2>&1; fi; }
log wait
while [ ! -f ../pipeline_ta.done ]; do sleep 20; done
log start
mkdir -p ../frames_tb
run scene_town_dog.py ../frames_tb 0 324 0 ../tba.log
log rendered
touch ../pipeline_tb.done
