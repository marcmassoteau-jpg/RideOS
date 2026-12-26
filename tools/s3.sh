#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
export IDF_TARGET=esp32s3
export PATH="$PWD/.tools/qemu/bin:$PATH"
mkdir -p build/idf
idf.py -C firmware -B "$PWD/build/idf" -DIDF_TARGET=esp32s3 build
grep -q '^CONFIG_IDF_TARGET="esp32s3"' firmware/sdkconfig
python tools/qemu.py
