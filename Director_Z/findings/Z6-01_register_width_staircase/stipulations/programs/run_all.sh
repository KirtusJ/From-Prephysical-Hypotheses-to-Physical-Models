#!/bin/bash
# usage: run_all.sh <new output dir>   (from the finding's directory)
set -u; O=$1; mkdir "$O" || exit 1
P=stipulations/programs/stip_sat.py
run(){ # t b mode opts
  python3 -I $P $1 $2 $3 $O/r_$3_t$1_b$2_$(echo $4 | tr ',' '_').json $4 | python3 -c "import sys,json; r=json.loads(sys.stdin.read()); print('$4', '$3', $1, $2, r['S2_result'], r.get('S2_model_sums_zero'), r['equations'])"
}
for m in vertex position; do
 for c in "5 1" "5 2" "6 2" "6 3"; do run $c $m lex; done
 for c in "5 1" "5 2" "6 2" "6 3" "7 3" "7 4"; do run $c $m lex,a0m; done
 for t in 5 6 7 8; do for b in 0 1 2 3 4 5; do [ $b -le $((t-3)) ] && run $t $b $m lex,nod; done; done
done
