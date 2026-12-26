# Shopping guide • US dollars • 24 Dec 2026

**First order** — One [Adafruit ESP32-S3 Reverse TFT Feather #5691](https://www.adafruit.com/product/5691), PCB antenna version, $24.95 listed before shipping and tax. Reuse a USB-C data cable for the Mac. Allow $5–10 if needed. No soldering or separate screen required for the first experiment. Check the [board guide](https://learn.adafruit.com/esp32-s3-reverse-tft-feather) before flashing.

The screen is small enough to validate page flow. It cannot validate the final display in sunlight. The 4 MB flash and 2 MB PSRAM are bench constraints. Do not assume EdgeESP will run unchanged.

## After the board works

See [parts CSV](bom.csv) for the sequence. Later amounts are planning allowances per line in USD. Confirm exact modules, connector types and voltage compatibility before ordering. Buy one item at a time.

- GPS first. Select a breakout with its own antenna and documented 3.3 V logic. Verify available UART pins against the display and USB. Test outdoors before attempting enclosure design.
- Storage second. Verify chip select, shared SPI transactions and card write recovery. Add the pressure sensor only after logging works.
- Defer the final panel, battery, charging design, mount, gaskets and PCB. Measure current and screen legibility first. Use USB power for the bench. Keep loose boards off the road.
