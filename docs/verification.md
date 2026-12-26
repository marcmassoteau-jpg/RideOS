# Implementation checklist and test evidence

2026-12-25 • macOS arm64 • no physical board revision tested

| Requirement | Test and reproduction | Expected | Result and remaining risk |
|---|---|---|---|
| R01 host | `sh tests/run.sh` | Handbook, BOM, demo, ride and dashboard pass | Passed locally. Linux CI pending |
| R01 replay | `build/host/rideos_replay 5` | 11 s elapsed, 9 active, 30 m | Identical output at 0, 1, 5, 10 and 100. See build/replay-0.txt locally. Explicit fix loss only |
| R02 input | `ctest --test-dir build/host -R buttons` | 30 events with bounce, hold and clock wrap | Passed in simulation. Validate 25 ms debounce on hardware |
| R02 display | [Feather procedure](feather.md) | Vendor build and visible SIM | Both builds passed. Display pending hardware |
| R03–09 | [Backlog](backlog.md) | Recorded evidence per stage | Open |

Replay uses seed 5691 for cadence. The fake clock advances by one second per frame.
At explicit GPS loss the calculator stops adding distance while active time continues.
The dashboard shows missing speed. BLE loss independently clears cadence.
Pause freezes active time and distance. The scripted example does not handle silent
GNSS gaps, GPX storage, reboot or live input yet.

- [x] Keep host CI independent of additional toolchains.
- [x] Compare playback rates and simulate three normalized buttons.
- [x] Compile the vendor example and lock the Feather dependencies.
- [ ] Run the physical button checklist.

Desktop test `sh tools/desktop.sh` passed locally on the Mac. Seven 240 × 135 BMPs
were saved in build/desktop. Label bounds checked automatically. These are
static scenario previews, including a pause label and a low Di2 battery warning.

ESP-IDF v5.5.1 compiled the serial demo for ESP32-S3. Image size 0x33070 bytes.
Run `source tools/idf-env.sh && python tools/qemu.py` after the IDF build.
Espressif QEMU 9.0.0 produced the expected 120 s, 900 m, 27.0 km/h marker in
build/idf/qemu.log. The harness stops the emulator after observing the marker.
This test covers CPU execution and serial output only. It cannot validate
the Feather display, physical buttons, USB wiring, radio, GPS or battery.

CAD test `.venv/bin/python tests/cad.py` passed the synthetic 20 × 10 × 5 mm
round trip and rejected a 1 mm overlap. See build/cad/calibration.step.
KiCad CLI 10.0.6 tested only against the bundled ecc83-pp demo. See
build/kicad-demo.rpt and build/kicad-demo-drc.rpt for the ERC and DRC results.
The Wokwi VS Code extension was verified by listing installed versions only.
No cloud execution or hardware upload.
