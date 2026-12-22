#!/usr/bin/env bash
# Run every papers/*/verify.py; fail if any check fails.
set -uo pipefail
cd "$(dirname "$0")/.."
python=${1:-python3}; bad=0; n=0
for f in papers/*/verify.py; do
  n=$((n + 1))
  if out=$("$python" "$f" 2>&1); then echo "ok   $f: $(tail -n 1 <<<"$out" | cut -c1-120)"
  else echo "FAIL $f"; tail -n 5 <<<"$out"; bad=$((bad + 1)); fi
done
echo "$n programs, $bad failed"
[ "$n" -gt 0 ] && [ "$bad" -eq 0 ]
