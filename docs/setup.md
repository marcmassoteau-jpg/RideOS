# Local development

From the folder containing README.md run `sh tools/doctor.sh` to inspect the host.
Run `sh tests/run.sh` for the offline checks and `build/host/rideos_replay 5` for a generated ride.
Clone `git@github.com:marcmassoteau-jpg/RideOS.git` and work on `main` or a task branch.
Keep personal tracks, credentials,
bench captures and identifiers under private/. Review filenames before staging. Never
publish a snapshot as part of setup. Use a separate directory to compare an upstream checkout.

## Mac

Use Apple Command Line Tools (`xcode-select --install`) and [Homebrew](https://brew.sh/).
Each command below opts into one installation. Run from the project root.
Large packages can take hours. Check free space with `df -h .` before each stage.
SDKs, archives, KiCad libraries and CAD wheels together can consume tens of GB.

| Command | Purpose |
|---|---|
| `bash tools/setup-mac.sh host` | Node, CMake, Ninja, uv and host checks |
| `bash tools/setup-mac.sh desktop` | SDL2 compatibility library and standalone LVGL build |
| `bash tools/setup-mac.sh feather` | Arduino CLI, ESP32 package and ST7789 libraries |
| `bash tools/setup-mac.sh cad` | Python 3.12 in .venv and a CadQuery solid check |
| `bash tools/setup-mac.sh electronics` | ngspice and KiCad CLI |
| `bash tools/setup-mac.sh wokwi` | Requires VS Code with code on PATH. Installs extension only |
| `bash tools/setup-mac.sh idf` | Separate ESP32-S3 serial build and Espressif Xtensa QEMU installation |

The IDF installer uses standalone uv-managed Python 3.12 and creates its own
environment. Run it outside any activated virtual environment. To reactivate IDF run
`source tools/idf-env.sh`. Run `python tools/qemu.py` for a 60-second serial check.
Do not flash or start a cloud simulation during setup. Check Wokwi licensing and
data transfer terms before running even a synthetic project. Optional tool versions
remain candidates until their respective builds pass.

## Linux and Raspberry Pi 5

On Ubuntu or 64-bit Raspberry Pi OS Bookworm use
`sudo apt update && sudo apt install build-essential cmake git python3 nodejs`.
Check CMake >= 3.22 and Node >= 18. Run `sh tests/run.sh` as in GitHub Actions.
Optional desktop development also needs `libsdl2-dev`. Host tests need no SDK,
radio, display server or network once the prerequisites are installed.

## Dashboard preview

On macOS run `bash tools/setup-mac.sh desktop`. On Linux with SDL2 development
headers run `sh tools/desktop.sh`. The first build downloads the pinned LVGL
checkout. Launch `build/desktop/rideos_desktop`. Left and Right change pages,
Space toggles simulated BLE loss, Escape exits. This is a static fixture with
3× zoom. The terminal replay has the moving clock. Inspect native-size BMPs
in build/desktop after the screenshot test.

## KiCad on this Mac

Open ~/Applications/KiCad/KiCad.app. The standard Homebrew cask needs admin
access for system-wide demos. For a user installation run `brew fetch --cask kicad`,
open the verified DMG in Finder, copy KiCad into ~/Applications and demos into
~/Library/Application Support/kicad. Select default library tables on first use.
To use the CLI in Terminal run
`export PATH="$HOME/Applications/KiCad/KiCad.app/Contents/MacOS:$PATH"`.
Run `kicad-cli version`. No shell startup file changes are needed.

The CAD environment is independent. Run `.venv/bin/python tests/cad.py` to
generate build/cad/calibration.step and check scale and collision detection.
