#!/bin/bash
# Run the renderer. Where systemd is available, cap its memory so it cannot starve a small server.
cd "$(dirname "$0")" || exit 1
if [ "$(id -u)" = 0 ] && command -v systemd-run >/dev/null; then
  exec systemd-run --quiet --scope -p MemoryMax=60M -p MemorySwapMax=0 -p CPUWeight=20 nice -n 15 ./sdf "$@"
fi
exec ./sdf "$@"
