#!/bin/sh
# Builds the Chrome Web Store upload: only the files the extension runs.
set -eu
cd "$(dirname "$0")"
version=$(python3 -c 'import json; print(json.load(open("manifest.json"))["version"])')
mkdir -p dist
out="dist/edp-solar-ha-extension-$version.zip"
rm -f "$out"
zip -q -X "$out" manifest.json service-worker.js success.html success.js success.css icons/*.png
echo "$out"
