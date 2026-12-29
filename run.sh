#!/bin/sh
# Runs every check (a few seconds). Compare with expected-output.txt.
set -e
cd "$(dirname "$0")"
python3 check_lemmas.py examples/*.txt
python3 spectral.py
python3 table.py
