#!/bin/bash
cd "$(dirname "$0")/proj2"
log() { echo "$1 $(date +%H:%M:%S)" >> ../pipeline_tcat.log; }
run() { s=$(python3 ../rng.py "$2" "$3" "$4"); if [ "$s" != "-1" ]; then python3 "$1" "$2/f_" "$s" "$4" 1080 1920 5 --set "$5" --hull --toon --step 2 > "$6" 2>&1; fi; }
log start
mkdir -p ../frames_tcat
run scene_town_cat.py ../frames_tcat 0 332 0 ../tcat.log
log rendered
python3 compose_town.py cfg_town_cat.py /home/user/Www/videos/in_this_town_katze.mp4 > ../ctcat.log 2>&1; log composed
touch ../pipeline_tcat.done
