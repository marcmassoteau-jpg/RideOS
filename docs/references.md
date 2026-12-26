# Reference shelf

- [Adafruit #5691](https://www.adafruit.com/product/5691) — exact bench variant, price and guide.
- [Shimano E-TUBE RIDE](https://bike.shimano.com/en-UK/products/apps/e-tube-ride.html) — reference phone behavior.
- [Shimano FRONT SHIFT NEXT](https://bike.shimano.com/stories/article/shimano-front-shift-next.html) — optional lever assignment.
- [Di2 Media Controls](https://github.com/NitorCreations/shimano-di2-media-controls) — Android button experiment. Gear telemetry remains unverified.
- [EdgeESP](https://github.com/cervellopl/EdgeESP) — compare FIT recording and navigation, check board assumptions.
- [OpenTrailPaper](https://github.com/RaemondBW/OpenTrailPaper) — offline maps and display power tradeoffs.
- [Bike Computer 32](https://github.com/lspr98/bike-computer-32) — mechanical reference.
- [GitHub CLI](https://cli.github.com/manual/gh_repo_create) and [Codex project instructions](https://developers.openai.com/codex/guides/agents-md/) — setup.

These are research leads. No third-party firmware or CAD is included. Record URL, revision, applicable license, attribution and test status before reuse.

## R01 review · 2026-12-24

Reviewed the four project READMEs for scope. EdgeESP uses a larger parallel TFT and is a useful FIT reference. OpenTrailPaper uses a 4.7-inch e-paper board with companion apps. Bike Computer 32 uses an ESP32-C3 for offline maps and GPX overlays. Di2 Media Controls handles Android button events. These are leads for later experiments. R01 uses the local mockup and original C++ code.

## Desktop simulator

[LVGL v9.3.0](https://github.com/lvgl/lvgl/commit/c033a98afddd65aaafeebea625382a94020fe4a7)
at c033a98afddd65aaafeebea625382a94020fe4a7, MIT, copyright 2025 LVGL Kft.
Compiled locally from a separate checkout. Retain its license and review bundled
font notices before distributing binaries. No upstream source files vendored.

[Espressif ESP-IDF v5.5.1](https://github.com/espressif/esp-idf/commit/fcae32885b0296b32044cb99ecbdc50d98dddb83)
at fcae32885b0296b32044cb99ecbdc50d98dddb83. Apache 2.0 at project root,
individual components have separate terms. Installed under .tools only.

[Adafruit ST7735/ST7789 1.12.0](https://github.com/adafruit/Adafruit-ST7735-Library/commit/d568339f957380ceb05dda57f6712c2704a6394f)
at d568339f957380ceb05dda57f6712c2704a6394f. The graphicstest_st7789
sketch carries an MIT notice. Preserve its full attribution. Adapt the installed
example only inside ignored build output. No vendor source distributed.
