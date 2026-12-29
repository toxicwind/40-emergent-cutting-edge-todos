#!/bin/bash
set -u
pass=0; fail=0
for d in $(ls -d [0-9]* | sort -V); do
  if [ -f "$d/main.ts" ]; then
    cp "$d/main.ts" "task$(echo $d | cut -d- -f1).ts"
    (bun install --silent && bun run "task$(echo $d | cut -d- -f1).ts" >/dev/null 2>&1)
    rc=$?
    rm -f "effect-bun-project/task$(echo $d | cut -d- -f1).ts"
  else
    (cd "$d" && python3 main.py >/dev/null 2>&1)
    rc=$?
  fi
  if [ $rc -eq 0 ]; then pass=$((pass+1)); else fail=$((fail+1)); echo "FAIL: $d (rc=$rc)"; fi
done
echo "VERIFY: PASS=$pass FAIL=$fail"
[ "$fail" -eq 0 ]
