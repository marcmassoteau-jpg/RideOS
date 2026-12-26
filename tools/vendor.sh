#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
src="${ARDUINO_SKETCHBOOK:-$HOME/Documents/Arduino}/libraries/Adafruit_ST7735_and_ST7789_Library/examples/graphicstest_st7789/graphicstest_st7789.ino"
mkdir -p build/vendor
sed '/^#if defined(ARDUINO_FEATHER_ESP32)/,/^#endif/d
  s/tft.init(240, 240);.*/pinMode(TFT_I2C_POWER, OUTPUT);\
  digitalWrite(TFT_I2C_POWER, HIGH);\
  pinMode(TFT_BACKLITE, OUTPUT);\
  digitalWrite(TFT_BACKLITE, HIGH);\
  tft.init(135, 240);/' "$src" > build/vendor/vendor.ino
grep -q '^  tft.init(135, 240);' build/vendor/vendor.ino
arduino-cli compile --jobs 4 --fqbn esp32:esp32:adafruit_feather_esp32s3_reversetft build/vendor
