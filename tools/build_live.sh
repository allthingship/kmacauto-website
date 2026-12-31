#!/bin/sh
# Full live build: static site + header option B + design polish on every page. usage: build_live.sh OUTDIR
set -e
D=$(dirname "$0"); OUT="$1"
SVC=$D/svc/out python3 -I $D/build_static.py "$OUT" live
for f in "$OUT"/*.html; do python3 -I $D/header_variants.py "$f" "$f" b; done
python3 -I $D/polish.py "$OUT"/*.html
