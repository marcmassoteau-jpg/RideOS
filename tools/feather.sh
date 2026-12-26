#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
board=esp32:esp32:adafruit_feather_esp32s3_reversetft
mkdir -p build/feather
cp firmware/feather/feather.ino firmware/core/button.hpp firmware/core/dashboard.* build/feather/
arduino-cli compile --jobs 4 --fqbn "$board" --output-dir build/feather-bin build/feather
