# Resume here

2026-12-26 • macOS 26.6.2 arm64 • main • remote: marcmassoteau-jpg/RideOS

- Publication checks: `python3 tests/check.py` and `sh tests/run.sh` passed locally
  on 2026-12-26, including all five host CTests. Remote CI remains unverified.
- R01 compiled and simulated. Baseline and expanded `sh tests/run.sh` passed
  with AppleClang 17. All five replay rates agreed. [Results](docs/verification.md).
- R02 compiled. Both Adafruit and RideOS builds passed. Simulated debounce passed. No physical board, display, Di2,
  GNSS, USB or road test. Remote CI and browser layout inspection pending.
- Installed Arduino CLI 1.5.1, Ninja 1.13.2, SDL2 compatibility 2.32.72,
  ngspice 47, Python 3.12.13 in .venv and Wokwi extension 5.0.1.
  Ninja built the host targets, SDL opened a dummy 240 × 135 window and
  ngspice computed 0.5 V for an ideal equal divider driven at 1 V.
- Resume with `sh tools/doctor.sh && sh tests/run.sh && build/host/rideos_replay 5`.
  Next follow the [Feather bench procedure](docs/feather.md) after explicit flash approval.
  Owner can identify a USB-C data cable and confirm #5691 if already on hand.
- Desktop compiled with LVGL 9.3.0. All six desktop CTests passed, including
  bounds checks on seven synthetic screens. Normal screen visually inspected.
  Launch `build/desktop/rideos_desktop`. Interactive input unverified.
- CadQuery 2.8.0 passed `.venv/bin/python tests/cad.py` including STEP round
  trip, scale and deliberate overlap detection. No physical fit inferred.
- ESP-IDF v5.5.1 compiled the ESP32-S3 serial example. Espressif QEMU 9.0.0
  reproduced the expected 900 m. Run `source tools/idf-env.sh && python tools/qemu.py`.
- KiCad 10.0.6 installed in ~/Applications. Bundled ecc83-pp demo ERC clean
  after default library setup. DRC reported two silkscreen edge warnings
  in build/kicad-demo-drc.rpt. No RideOS electrical validation.

- RideOS Lab in lab/index.html includes CAD downloads and a simulated GPIO bench. Run node lab/test.cjs. No hardware qualification.

- Lab V2 ran in Chromium at 1366x900 and 390x844 from the local HTML. R3 enclosure and power study in lab/r3. No ingress, material or battery testing.
- Linux ESP-IDF 5.5.1, Xtensa GCC 14.2, QEMU Xtensa 9.0.0 esp32s3. Seven dashboard frames and the 900 m demo passed. See lab/evidence/uart.txt. Synthetic UART, no hardware display or radio qualification.

- R4 glass study in lab/r4. Linux CI now handles CAD calibration after macOS capacity failures.

- R4 visual concept, Blender, GLB, offline viewer and engineering report in lab/r4. CI run 51996654450 passed all four jobs. Component references provisional.

- R5 fit prototype and cost calculator in lab/r5. STEP round trip and pair checks passed locally. KiCad placement only. Synthetic engineering estimates, no fabrication or IP testing.
