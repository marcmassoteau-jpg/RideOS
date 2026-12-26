#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
test -d .tools/lvgl || git clone --depth 1 --branch v9.3.0 https://github.com/lvgl/lvgl.git .tools/lvgl
test "$(git -C .tools/lvgl rev-parse HEAD)" = c033a98afddd65aaafeebea625382a94020fe4a7
cmake -S .tools/lvgl -B build/lvgl -DLV_BUILD_CONF_PATH="$PWD/simulator/lv_conf.h" -DCONFIG_LV_BUILD_DEMOS=OFF -DCONFIG_LV_BUILD_EXAMPLES=OFF
cmake --build build/lvgl --target lvgl -j 4
cmake -S . -B build/desktop -DRIDEOS_DESKTOP=ON
cmake --build build/desktop -j 4
ctest --test-dir build/desktop --output-on-failure
