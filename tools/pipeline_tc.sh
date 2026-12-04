#!/bin/bash
cd "$(dirname "$0")/proj2"
log() { echo "$1 $(date +%H:%M:%S)" >> ../pipeline_tc.log; }
while [ ! -f ../pipeline_ta.done ]; do sleep 20; done
python3 compose_town.py cfg_town_phone.py /home/user/Www/videos/in_this_town_handy.mp4 > ../cta.log 2>&1; log composedA
while [ ! -f ../pipeline_tb.done ]; do sleep 20; done
python3 compose_town.py cfg_town_dog.py /home/user/Www/videos/in_this_town_hund.mp4 > ../ctb.log 2>&1; log composedB
touch ../pipeline_tc.done
