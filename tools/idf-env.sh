# Source from the project root after installing ESP-IDF.
export IDF_TOOLS_PATH="$PWD/.tools/espressif"
export PATH="$IDF_TOOLS_PATH/python_env/idf5.5_py3.12_env/bin:$PATH"
. "$PWD/.tools/esp-idf/export.sh" || return 1
export PATH="$IDF_TOOLS_PATH/tools/qemu-xtensa/esp_develop_9.0.0_20240606/qemu/bin:$PATH"
