#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
python3 tests/check.py
node tests/demo.cjs
node lab/test.cjs
cmake -S . -B build/host
cmake --build build/host
ctest --test-dir build/host --output-on-failure
