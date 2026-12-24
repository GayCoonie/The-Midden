#!/bin/bash
# inkall.sh STYLE NAME PARAMS... : inks out/sk_NAME.skb -> out/STYLE_NAME.oub
cd /home/claude/w/out; S=$1; N=$2; shift 2; T0=$(date +%s)
../code/brush $S sk_$N.skb ${S}_$N.oub.tmp "$@" && mv ${S}_$N.oub.tmp ${S}_$N.oub; echo "$S $N exit $? $(( $(date +%s)-T0 ))s $(stat -c %s ${S}_$N.oub)" >> ink.log
