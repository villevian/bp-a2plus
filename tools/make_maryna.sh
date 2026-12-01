#!/bin/sh
# Rebuild Maryna's bp_page-based lessons (A2, simplified). Usage: sh make_maryna.sh /path/to/bp-maryna CODE
set -e; D=$1; C=$2; T=$(dirname "$0")
python3 $T/build_a2_1-2.py $D/lessons/1-2 $C
python3 $T/build_a2_hw_1-2_easy.py $D/lessons/1-2/all/hw.html $C
cp $D/lessons/1-2/all/hw.html $D/lessons/1-2/all-classic/hw.html
python3 $T/build_a2_1-3_hw_reading.py $D/lessons/1-3/all/hw.html $C
python3 $T/build_student_home.py $D/index.html cfg_maryna
echo built $D
