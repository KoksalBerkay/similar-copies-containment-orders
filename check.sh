#!/bin/sh
set -eu
cd "$(dirname "$0")"
compiler=${LEAN:-${LEAN_OVERRIDE:-lean}}
"$compiler" --version | grep -F 'version 4.36.0,' >/dev/null
report=$(mktemp)
trap 'rm -f "$report"' EXIT
"$compiler" -DwarningAsError=true ContainmentChecks.lean > "$report" || { cat "$report"; exit 1; }
cat "$report"
diff -u AXIOMS.txt "$report"
export PYTHONDONTWRITEBYTECODE=1
python3 verify.py
python3 crosscheck.py
