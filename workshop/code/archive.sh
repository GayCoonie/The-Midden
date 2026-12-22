#!/bin/bash
# archive.sh [FOLDER] - packs the workspace into the archives of the Workshop folder, and the older pen paths into one for the WIP folder.
# Left out: the two compiled programs, caches, the Unicode chart PDFs (looked at, not ours to pass on) and everything that the scripts make again by themselves.
cd /home/claude/w; D=${1:-up/arc}; mkdir -p "$D"; export XZ_OPT='-T2 -6'; T="tar --sort=name --mtime=2026-12-22T12:00Z --owner=0 --group=0 --numeric-owner"
say(){ echo "$(date +%H:%M:%S) $*"; }
$T --exclude=__pycache__ --exclude=code/brush --exclude=code/skel --exclude=code/dbg --exclude='data/U1*.pdf' --exclude='*.pyc' -cJf "$D/workshop-code-and-recipes.tar.xz" STATE.md code data docs/src page/src page/data.js page/wode-slices.json page/ring-slices.json $(ls out/*.json out/*.log out/*.fea) && say code $(stat -c %s "$D/workshop-code-and-recipes.tar.xz")
$T -cJf "$D/workshop-pen-paths.tar.xz" $(ls out/sk_*.skb) out/lgc_W.pkl out/lgc_R.pkl out/W_lgc.pkl out/R_lgc.pkl out/sub && say paths $(stat -c %s "$D/workshop-pen-paths.tar.xz")
$T -cJf "$D/workshop-inked-outlines.tar.xz" $(ls out/W_*.oub out/R_*.oub) out/inked && say outlines $(stat -c %s "$D/workshop-inked-outlines.tar.xz")
if [ -z "$NOSRC" ]; then [ -f "$D/workshop-sources.tar.xz" ] && say "sources kept as they are"; fi
$T -cJf "$D/WIP-05-pen-paths-before-each-repair.tar.xz" out/premend out/prewhole out/preknob out/oldgw && say before-repairs $(stat -c %s "$D/WIP-05-pen-paths-before-each-repair.tar.xz")
$T -czf "$D/WIP-04-second-look-review-pictures.tar.gz" -C wip second-look && say pictures $(stat -c %s "$D/WIP-04-second-look-review-pictures.tar.gz")
say ARCDONE
