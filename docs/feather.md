# R02 · Feather bench plan

Use one [Adafruit ESP32-S3 Reverse TFT Feather #5691](https://www.adafruit.com/product/5691) with the PCB antenna and a USB-C data cable. The listed board price is $24.95 before shipping and tax. The built-in 1.14-inch 240 × 135 ST7789 display is for the bench. See the [shopping guide](../hardware/buy.md).

## First build

1. Select the exact Reverse TFT Feather in the Arduino ESP32 board package. Compile the vendor display example, record the board identifier, build settings and working package and library versions. Pin the verified versions and write down the build and USB upload commands.
2. Confirm the display orientation, backlight and power. The [pinout](https://learn.adafruit.com/esp32-s3-reverse-tft-feather/pinouts) specifies that TFT_I2C_POWER must be high. Keep all board details in the adapter.
3. Render the [dashboard](../firmware/core/dashboard.hpp) with simulated values. Keep SIM visible on all three pages. Show a dash for unavailable readings and zero for a measured zero.
4. Map the buttons as proposed below. Count one event per debounced press and require release before accepting another. Keep the clock monotonic across timer wrap.

| Button | Press level | Proposed action |
|---|---|---|
| D1 | High | Previous page |
| D2 | High | Next page |
| D0 | Low | Toggle simulated radio loss and fresh samples |

D0 doubles as BOOT. Release it before resetting. The two other buttons are active high, so test their idle levels independently.

## Acceptance

Record a photo of each page and the SIM label. Press each button ten times and compare 30 physical presses against the serial event log. Include a long hold and both page wraparounds. Require exactly one action per press. Verify that radio loss hides the sensor fields, leaves elapsed time and distance visible, and that restoration supplies fresh samples. Record the firmware revision, versions, counts and failures in the [bench log](bench.md).

The [button filter](../firmware/core/button.hpp) accepts a normalized pressed
level and a wrapping millisecond counter. Poll continuously. Require 25 ms
stable for both press and release. Run `ctest --test-dir build/host -R buttons`
after the host build. This timing is provisional until measured.

## Compile the RideOS adapter

From the project root run `sh tools/feather.sh`. It stages copies of the portable
sources under build/feather and writes binaries to build/feather-bin.
The [adapter](../firmware/feather/feather.ino) uses the
[Espressif board variant](https://github.com/espressif/arduino-esp32/blob/3.3.12/variants/adafruit_feather_esp32s3_reversetft/pins_arduino.h)
and [Adafruit pinouts](https://learn.adafruit.com/esp32-s3-reverse-tft-feather/pinouts).
Use only #5691 with 4 MB flash and 2 MB PSRAM for this procedure.
The synthetic totals stay fixed during button testing. No radio commands are sent.

Only when ready for a physical test, identify the board port with
`arduino-cli board list`. Replace PORT below with that device. Upload replaces
the program on the selected board. Close the serial monitor before uploading.

```sh
arduino-cli upload --fqbn esp32:esp32:adafruit_feather_esp32s3_reversetft --port PORT --input-dir build/feather-bin
arduino-cli monitor --port PORT --config baudrate=115200
```

If the port disappears, hold D0, tap Reset, release D0, then list ports again.
Use the bootloader port for upload. Reset with D0 released and recheck the port
before opening the monitor. Do not count bootloader presses in the test.

## Mac compile record · 2026-12-25

Arduino CLI 1.5.1, esp32:esp32 3.3.12, Adafruit ST7735/ST7789 1.12.0,
GFX 2.0.1, BusIO 1.17.4, seesaw 1.8.0 and SD 1.3.0.
The board defaults select 4 MB QIO flash, QSPI PSRAM, TinyUSB with CDC on boot
and TinyUF2 no OTA. Verify with
`arduino-cli board details -b esp32:esp32:adafruit_feather_esp32s3_reversetft`.

| Compile-only test | Program bytes | Global RAM bytes | Local evidence |
|---|---:|---:|---|
| `sh tools/vendor.sh` | 406744 | 56192 | build/vendor-build.log |
| `sh tools/feather.sh` | 403204 | 56488 | build/feather-build.log |

The vendor script adapts the installed graphics test for board-defined pins,
power, backlight and 135 × 240 initialization. The RideOS adapter rotates to
landscape. Orientation, brightness, boot and button levels remain unverified.
