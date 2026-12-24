#!/bin/bash
# inkall.sh g|i|r PARTS - inks the icons of one hand in parallel
rm -f /tmp/code/ink/$([ $1 = g ] && echo Wgoth || { [ $1 = i ] && echo Winsular || echo R; }).*.pkl
for p in $(seq 0 $(($2-1))); do timeout 170 /tmp/code/r.sh $1 inkcode.py $p $2 & done; wait
