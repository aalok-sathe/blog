#!/bin/sh
# Fails if any published JPEG/TIFF still contains an EXIF block. Usage: scripts/check-no-exif.sh public
dir="${1:-public}"
bad=$(find "$dir" -type f \( -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.tif' -o -iname '*.tiff' \) -exec grep -l -a 'Exif' {} + 2>/dev/null)
if [ -n "$bad" ]; then echo "ERROR: EXIF metadata found in published files:"; echo "$bad"; exit 1; fi
echo "OK: no EXIF in published images"
