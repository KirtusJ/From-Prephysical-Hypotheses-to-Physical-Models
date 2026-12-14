#!/bin/bash
# replay each of the 31 scripts alone in a fresh directory; record exit code, duration, digests
P=/tmp/claude-0/s/050015275126/scratchpad/pshpkg; SRC=$P/x/output/psh-acr; R=$P/replay1
mkdir $R || exit 9
for s in $SRC/*.py; do b=$(basename $s .py); d=$R/$b; mkdir $d; cp $s $d/; t0=$(date +%s)
  (cd $d && timeout 1500 python3 -I $b.py > stdout.txt 2> stderr.txt); rc=$?; t1=$(date +%s)
  for o in $(ls $d | grep -v "^$b.py$\|stdout.txt\|stderr.txt"); do
    if cmp -s $d/$o $SRC/$o; then m=SAME; else m=DIFF; fi
    echo "$b rc=$rc secs=$((t1-t0)) out=$o $m $(sha256sum < $d/$o | cut -c1-16)" >> $R/status.txt; done
  [ -z "$(ls $d | grep -v "^$b.py$\|stdout.txt\|stderr.txt")" ] && echo "$b rc=$rc secs=$((t1-t0)) NO_OUTPUT" >> $R/status.txt
done; echo DONE >> $R/status.txt
