#!/usr/bin/env bash
set -euo pipefail

TREE_DIR="${1:-$HOME/android/lineage}"
DEVICE="lavender"
ROMTYPE="UNOFFICIAL"
GITHUB_REPO="notmihnea1/PenisUI"
PRODUCT_OUT="${TREE_DIR}/out/target/product/${DEVICE}"
OUT_JSON="${2:-$HOME/PenisUI/ota/${DEVICE}_${ROMTYPE}.json}"

BUILD_PROP=""
for candidate in \
  "${PRODUCT_OUT}/system/build.prop" \
  "${PRODUCT_OUT}/obj/ETC/system_build_prop_intermediates/build.prop"; do
  if [[ -f "$candidate" ]]; then
    BUILD_PROP="$candidate"
    break
  fi
done

if [[ -z "$BUILD_PROP" ]]; then
  echo "Error: build.prop not found under ${PRODUCT_OUT}" >&2
  exit 1
fi

ZIP_PATH=$(find "$PRODUCT_OUT" -maxdepth 1 -type f -name "lineage-PenisUI-*-${ROMTYPE}-${DEVICE}.zip" -printf '%T@ %p\n' | sort -nr | head -n1 | cut -d' ' -f2-)
if [[ -z "${ZIP_PATH:-}" || ! -f "$ZIP_PATH" ]]; then
  echo "Error: No matching ROM zip found in ${PRODUCT_OUT}" >&2
  exit 1
fi

FILENAME=$(basename "$ZIP_PATH")
DATETIME=$(grep -m1 '^ro\.build\.date\.utc=' "$BUILD_PROP" | cut -d'=' -f2 | tr -d '\r')
VERSION=$(echo "$FILENAME" | sed -nE 's/^lineage-PenisUI-([0-9]+\.[0-9]+(\.[0-9]+)?)-.*$/\1/p')
VERSION="${VERSION:-1.1.4}"

SIZE=$(stat -c%s "$ZIP_PATH")
SHA256=$(sha256sum "$ZIP_PATH" | awk '{print $1}')
echo "${SHA256}  ${FILENAME}" > "${ZIP_PATH}.sha256sum"

URL="https://github.com/${GITHUB_REPO}/releases/download/v${VERSION}/${FILENAME}"
mkdir -p "$(dirname "$OUT_JSON")"

cat > "$OUT_JSON" <<JSON
{
  "response": [
    {
      "datetime": ${DATETIME},
      "filename": "${FILENAME}",
      "id": "${SHA256}",
      "romtype": "${ROMTYPE}",
      "size": ${SIZE},
      "url": "${URL}",
      "version": "${VERSION}"
    }
  ]
}
JSON

echo "Generated ${OUT_JSON}:"
cat "$OUT_JSON"
