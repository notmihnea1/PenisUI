#!/usr/bin/env bash
# Run from the LineageOS source root: bash /path/to/PenisUI/scripts/apply_branding.sh
# Skips copyright/credit lines and XML comments, which keep the upstream name.
set -e
LIST="$(dirname "$(readlink -f "$0")")/branding_files.txt"
while read -r f; do
  sed -i '/Copyright\|The LineageOS Project\|<!--/!s/LineageOS/PenisUI/g' "$f"
done < "$LIST"
echo "branding applied to $(wc -l < "$LIST") files"
