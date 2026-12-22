#!/bin/bash
# Run solidcraft-cli in a sandbox: no root, no home access, hard memory cap, and first in line to be killed if RAM runs out.
# Usage: sc.sh <solidcraft-cli arguments>. Files are read and written in the state folder /var/lib/motostylus-sc.
# Refuse to start unless the cap plus 300 MB is really free: on 2026-12-22 a build with less stalled the whole server twice.
cap=${SC_MEM:-450}; free=$(awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo)
if [ "$free" -lt $((cap + 300)) ]; then echo "error: only $free MB free, need $((cap + 300)) MB. Not started." >&2; exit 75; fi
CLI=${SOLIDCRAFT_CLI:-/opt/solidcraft/0.67.1/cli/solidcraft-cli-0.67.1-linux-x86_64/solidcraft-cli}
exec systemd-run --quiet --wait --pipe --collect -p DynamicUser=yes -p StateDirectory=motostylus-sc \
  -p WorkingDirectory=/var/lib/motostylus-sc -p MemoryMax=${cap}M -p MemorySwapMax=0 -p OOMScoreAdjust=1000 \
  -p RuntimeMaxSec=${SC_SEC:-90} -p CPUWeight=20 -p Nice=10 -p ProtectHome=yes -p ProtectSystem=strict -p PrivateTmp=yes \
  -p NoNewPrivileges=yes -p PrivateNetwork=yes "$CLI" "$@"
