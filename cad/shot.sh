#!/bin/bash
# shot.sh <name.sc> <out.png> [snapshot options]: render a design to /tmp/<out.png>
cd "$(dirname "$0")"; i=$1; o=$2; shift 2
./sc.sh snapshot --in "$i" --out "$o" --no-grid --no-axes "$@" </dev/null >/tmp/shot.log 2>&1 || { tail -c 600 /tmp/shot.log; exit 1; }
cp "/var/lib/private/motostylus-sc/$o" "/tmp/$o"
