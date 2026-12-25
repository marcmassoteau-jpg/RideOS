# First ride prototype

The reference bike is a Scott Addict 30 with Shimano 105 Di2. Start with a USB-powered bench prototype.

## Hardware checklist

| Part | Selection criteria | When to buy |
| --- | --- | --- |
| ESP32-S3 development board | USB data connection, exposed UART and SPI pins | Bench test |
| GNSS receiver | UART output with speed and fix status, compatible logic levels | Outdoor speed test |
| Display | Readable in direct sunlight, compatible SPI interface | After measuring available space |
| Heart rate and cadence sensors | Bluetooth LE, separate cadence sensor if the power meter lacks cadence | After testing the Bluetooth receiver |
| Power meter | Verify crank or pedal compatibility and Bluetooth support | Optional |

Record board revision, pin assignments, supply voltage and measured current before choosing a battery. Measure the cockpit and mount before designing the enclosure.

## Integration order

1. Run the simulator and compare the board's serial output with the desktop result.
2. Feed recorded GNSS samples into the shared ride logic. Use a monotonic clock and convert speed to meters per second. Pause at the last valid sample if the fix expires. Resume with a fresh sample.
3. Compare distance and elapsed time on a known route. Record dropouts and recovery times.
4. Add live display and Bluetooth sensors one at a time. Verify the exact Di2 rear derailleur model and available telemetry before planning gear indicators.
5. Measure power draw with the display and sensors active. Use the result to size the battery for a long ride.
