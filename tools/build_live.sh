#!/bin/sh
# Full live build: static site + header option B + design polish on every page. usage: build_live.sh OUTDIR
set -e
D=$(dirname "$0"); OUT="$1"
SVC=$D/svc/out python3 -I $D/build_static.py "$OUT" live
for f in "$OUT"/*.html; do python3 -I $D/header_variants.py "$f" "$f" b; done
python3 -I $D/polish.py "$OUT"/*.html
# Jan 1: service page badges use the home page's own moving pictures (cut from kmac-hero-badges-10-moving.gif)
cp $D/homebadges/*.gif "$OUT"/assets/
# Jan 1: windshield + wiper badges (single GIFs and the 12-badge home row)
cp $D/glass-assets/kmac-badge-*-moving.gif "$OUT"/assets/
