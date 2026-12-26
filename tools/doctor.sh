#!/bin/sh
cd "$(dirname "$0")/.." || exit 1
uname -sm
if command -v sw_vers >/dev/null; then sw_vers -productVersion; fi
df -h .
check() {
    if command -v "$1" >/dev/null; then
        printf '%s  ' "$1"
        "$@" 2>&1 | head -3
    else
        echo "Missing: $1"
    fi
}
for tool in git python3 node cmake ctest c++ ninja uv sdl2-config ngspice; do
    check "$tool" --version
done
if test -d "$HOME/Library/Arduino15" || test -d "$HOME/.arduino15"; then
    check arduino-cli version
    printf "ESP32 core "
    ls "$HOME/Library/Arduino15/packages/esp32/hardware/esp32" 2>/dev/null || ls "$HOME/.arduino15/packages/esp32/hardware/esp32" 2>/dev/null || echo "Missing ESP32 core"
else
    command -v arduino-cli || echo "Missing Arduino CLI"
fi
PATH="$HOME/Applications/KiCad/KiCad.app/Contents/MacOS:/Applications/KiCad/KiCad.app/Contents/MacOS:$PATH"
check kicad-cli version
if test -f build/lvgl/lib/liblvgl.a; then printf "LVGL "; git -C .tools/lvgl describe --tags --always; else echo "Missing LVGL build"; fi
PATH="$PWD/.tools/espressif/tools/qemu-xtensa/esp_develop_9.0.0_20240606/qemu/bin:$PATH"
if test -d .tools/esp-idf/.git; then printf "ESP-IDF "; git -C .tools/esp-idf describe --tags --always; fi
if command -v idf.py >/dev/null; then check idf.py --version; else echo "IDF inactive. Source tools/idf-env.sh after install"; fi
check qemu-system-xtensa --version
check .venv/bin/python -B -c 'from importlib.metadata import distributions; print(next((d.version for d in distributions() if d.name.lower()=="cadquery"),"Missing CadQuery"))'
if [ -d "$HOME/.vscode/extensions" ]; then
    ls "$HOME/.vscode/extensions" | grep '^wokwi\.' || echo "Missing Wokwi extension"
fi
