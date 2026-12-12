#!/bin/bash
cd <scratch>/neon_consolidated/run1
for s in <scratch>/neon_consolidated/in/zip/scripts/*.py; do n=$(basename $s .py); t0=$(date +%s)
  timeout 420 python3 -I -c "import sys,runpy; sys.path.insert(0,'<scratch>/neon_consolidated/in/zip/scripts'); sys.dont_write_bytecode=True; runpy.run_path('$s', run_name='__main__')" > $n.out 2>&1
  echo "$n exit=$? $(( $(date +%s)-t0 ))s" >> STATUS.txt
done
echo ALLDONE >> STATUS.txt
