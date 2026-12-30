#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
g++ -O2 -std=c++17 -o /tmp/dp873_test src/dp873.cpp
for k in 2 3 4 5 6 7 8 9; do nice -n 10 /tmp/dp873_test 300 $k; done
python3 src/verify.py data/results.json
nice -n 10 python3 -u src/second_implementation.py
echo "ALL TESTS OK"
