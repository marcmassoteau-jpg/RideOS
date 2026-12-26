#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
[[ $(uname) == Darwin ]] || exit 1
case ${1:-} in
  host)
    xcode-select -p >/dev/null || { xcode-select --install; exit 1; }
    for item in node cmake ninja uv; do
      command -v "$item" >/dev/null || brew install "$item"
    done
    sh tests/run.sh ;;
  feather)
    command -v arduino-cli >/dev/null || brew install arduino-cli
    arduino-cli core update-index
    arduino-cli core install esp32:esp32@3.3.12
    arduino-cli lib install --no-deps "Adafruit BusIO@1.17.4" "Adafruit GFX Library@2.0.1" \
      "Adafruit seesaw Library@1.8.0" "SD@1.3.0" "Adafruit ST7735 and ST7789 Library@1.12.0"
    sh tools/vendor.sh
    sh tools/feather.sh ;;
  cad)
    command -v uv >/dev/null || brew install uv
    test -x .venv/bin/python || uv venv --python 3.12 .venv
    uv pip install --python .venv/bin/python -r tools/cad-macos-arm64.txt
    .venv/bin/python tests/cad.py ;;
  electronics)
    command -v ngspice >/dev/null || brew install ngspice
    PATH="$HOME/Applications/KiCad/KiCad.app/Contents/MacOS:/Applications/KiCad/KiCad.app/Contents/MacOS:$PATH"
    command -v kicad-cli >/dev/null || brew install --cask kicad
    kicad-cli version ;;
  desktop)
    command -v sdl2-config >/dev/null || brew install sdl2
    sh tools/desktop.sh ;;
  wokwi)
    code --install-extension wokwi.wokwi-vscode
    code --list-extensions --show-versions | grep wokwi ;;
  idf)
    for lib in libgcrypt glib pixman sdl2 libslirp; do
      brew list --versions "$lib" >/dev/null || brew install "$lib"
    done
    command -v uv >/dev/null || brew install uv
    uv python install 3.12
    export PATH="$(dirname "$(uv python find --managed-python --no-project --system 3.12)"):$PATH"
    export IDF_TOOLS_PATH="$PWD/.tools/espressif"
    test -d .tools/esp-idf || git clone --depth 1 --branch v5.5.1 --recursive --shallow-submodules https://github.com/espressif/esp-idf.git .tools/esp-idf
    test "$(git -C .tools/esp-idf rev-parse HEAD)" = fcae32885b0296b32044cb99ecbdc50d98dddb83
    .tools/esp-idf/install.sh esp32s3
    set +u
    source .tools/esp-idf/export.sh
    idf.py -C firmware -B "$PWD/build/idf" -DIDF_TARGET=esp32s3 -DSDKCONFIG="$PWD/build/idf/sdkconfig" build
    python "$IDF_PATH/tools/idf_tools.py" install qemu-xtensa
    source tools/idf-env.sh
    qemu-system-xtensa --version
    python tools/qemu.py ;;
  *) echo 'Choose host, feather, cad, electronics, desktop, wokwi or idf'; exit 2 ;;
esac
