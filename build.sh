#!/bin/bash
set -euo pipefail

cd ./blog
for i in *.md; do
  echo "$i" &&
  pandoc -s "$i" \
    -o "$i.html" \
    -c article-style.css \
    --include-before-body=article-nav.html \
    --lua-filter=heading-links.lua \
    --highlight-style=zenburn
done
cd ..
