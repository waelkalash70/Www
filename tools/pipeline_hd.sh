#!/bin/bash
cd "$(dirname "$0")/proj2"
log() { echo "$1 $(date +%H:%M:%S)" >> ../pipeline_hd.log; }
run() { s=$(python3 ../rng.py "$2" "$3" "$4"); if [ "$s" != "-1" ]; then python3 "$1" "$2/f_" "$s" "$4" 1080 1920 5 --set "$5" --hull --toon --step 2 > "$6" 2>&1; fi; }
log start
mkdir -p ../frames_r_hd ../frames_m_hd
run scene_ronaldo_toon.py ../frames_r_hd 0 546 0 ../rh1.log
run scene_ronaldo_toon.py ../frames_r_hd 547 628 60 ../rh2.log
run scene_ronaldo_toon.py ../frames_r_hd 629 821 120 ../rh3.log
log "ronaldo rendered"
python3 compose_r_hd.py /home/user/Www/videos/pov_ronaldo_hd.mp4 > ../crh.log 2>&1; log "ronaldo composed"
run scene_messi_toon.py ../frames_m_hd 0 553 0 ../mh1.log
run scene_messi_toon.py ../frames_m_hd 554 645 60 ../mh2.log
run scene_messi_toon.py ../frames_m_hd 646 840 120 ../mh3.log
log "messi rendered"
python3 compose_m_hd.py /home/user/Www/videos/pov_messi_hd.mp4 > ../cmh.log 2>&1; log "messi composed"
touch ../pipeline_hd.done
