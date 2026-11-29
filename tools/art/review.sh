#!/bin/bash
# Usage: review.sh name id... — renders a contact sheet PNG into $SHEETS (default /tmp)
out=${SHEETS:-/tmp}; name=$1; shift
P="$(dirname "$0")/../../app/src/main/assets/pictures"
files=(); for id in "$@"; do files+=("$P/$id.svg"); done
python3 "$(dirname "$0")/sheet.py" "$out/$name.svg" "${files[@]}" && rm -f "$out/$name.svg.png" && qlmanage -t -s 1500 -o "$out" "$out/$name.svg" >/dev/null 2>&1; ls "$out/$name.svg.png"
