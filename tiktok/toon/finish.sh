#!/bin/bash
# finish.sh <filmed.mp4> <sound.wav> <out.mp4>: two-pass, under 3.5 MB so browser upload works
P=$(mktemp -u); K=$(python3 -c "import subprocess;d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','$1']));print(int(23200/d-135))")
ffmpeg -v error -y -i "$1" -c:v libx264 -preset slow -b:v ${K}k -pix_fmt yuv420p -pass 1 -passlogfile $P -an -f mp4 /dev/null
ffmpeg -v error -y -i "$1" -i "$2" -map 0:v -map 1:a -c:v libx264 -preset slow -b:v ${K}k -pix_fmt yuv420p -pass 2 -passlogfile $P -c:a aac -b:a 128k -shortest -movflags +faststart "$3"; rm -f $P*
