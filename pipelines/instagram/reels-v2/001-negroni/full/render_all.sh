#!/bin/zsh
# render_all.sh look...: full build (render, balance, mix, gates) for each look in turn; one line of results per look
cd "$(dirname "$0")"
for w in "$@"; do
  python3 build.py $w --workers 3 > $w/build.log 2>&1
  echo "$(date +%H:%M) $w: $(grep -E 'ALL PASS|SOME GATES' $w/build.log | tail -1) balance=$(grep -E '^pass ' $w/build.log | tail -1 | awk '{print $2}')"
done
echo DONE
