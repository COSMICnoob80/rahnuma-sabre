#!/usr/bin/env bash
# Captures beat frames from the web build using headless Chrome (puppeteer-core).
# Usage: ./capture.sh [base-url] [out-dir]
set -euo pipefail
BASE="${1:-http://localhost:8917/}"
OUT="${2:-$(dirname "$0")/frames}"
mkdir -p "$OUT"
CHROME="${CHROME_BIN:-/usr/bin/google-chrome}" \
BASE_URL="$BASE" OUT_DIR="$OUT" \
node "$(dirname "$0")/capture.js"
