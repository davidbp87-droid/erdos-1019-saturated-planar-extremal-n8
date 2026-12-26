#!/bin/sh
set -e
cd "$(dirname "$0")"
nice -n 10 python3 solve1019.py 8 > results1019.txt
nice -n 10 python3 verify.py
