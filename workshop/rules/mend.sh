#!/bin/bash
# mend.sh WORDS.json SOURCE:SCRIPT ... - goes round everyword.py, prune.py and fixup.py, three times or TURNS times, until the list has few wrong forms left. JOBS says how many scripts at a time
cd "$(dirname "$0")"; export MORE=$1; shift; mkdir -p /tmp/mend
one(){ sc=${1#*:}; l=/tmp/mend/$sc.log; : > $l
  for turn in $(seq ${TURNS:-3}) 9; do
    d=/tmp/mend/$sc$turn; mkdir -p $d; JOBS=1 python3 everyword.py $MORE $d $sc >> $l 2>&1; [ $turn = 9 ] && break
    WRONG=$d JOBS=1 python3 prune.py $1 >> $l 2>&1; WRONG=$d JOBS=1 python3 fixup.py $1 >> $l 2>&1
  done; echo $sc end >> $l; }
export -f one; printf '%s\n' "$@" | xargs -P ${JOBS:-4} -I{} bash -c 'one {}'
