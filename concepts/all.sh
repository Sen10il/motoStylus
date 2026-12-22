#!/bin/bash
# Rebuild every concept picture. Needs gcc, python3 with Pillow, and the fonts (see docs/engineering.md).
set -e
cd "$(dirname "$0")"; mkdir -p out
gcc -O3 -march=native -ffast-math -o sdf src/sdf.c -lm -lpthread
for i in 0 1 2 3; do
  ./run.sh $i 0 0 1000 1200 2 out/h$i.ppm   # both parts, perspective
  ./run.sh $i 1 1 620 800 2 out/f$i.ppm     # front, to scale
  ./run.sh $i 2 3 620 800 2 out/z$i.ppm     # detent, cut from the front
  ./run.sh $i 4 2 620 800 2 out/s$i.ppm     # side, cut
  ./run.sh $i 4 4 620 800 2 out/q$i.ppm     # detent, cut from the side
done
./run.sh 0 1 5 700 1000 2 out/vit.ppm; INV=1 ./run.sh 0 1 5 700 1000 2 out/svart.ppm
# Release ring: OPEN = arm angle in degrees, FX/FY = finger position from the ring centre in mm
OPEN=0  FX=0    FY=0    ./run.sh 4 3 6 640 780 2 out/r1.ppm
OPEN=27 FX=9.2  FY=6.9  ./run.sh 4 3 6 640 780 2 out/r2.ppm
OPEN=0  FX=20 FY=26.8 ./run.sh 4 3 6 640 780 2 out/r3.ppm
python3 src/sheets.py
