# Portability boundaries

| Layer | Owns | Test without bike |
|---|---|---|
| Core | Ride state, freshness, units, page selection | Fake clock and deterministic input |
| Inputs | GNSS, standard BLE sensors, optional Di2 | Replay synthetic observations |
| Outputs | Display, file writer, serial diagnostics | Check view model and parse saved track |
| Board | Pins, power rails, USB, radio setup | Compile per board, then test on bench |

## R01 dashboard contract

Create a [dashboard](../firmware/core/dashboard.hpp) in simulated or live mode. Use a separate instance for each data source mode. Call `next()` and `previous()` to cycle Ride, Drivetrain and Climb. Render the mode on every page. The [host tests](../tests/dashboard_test.cpp) show the input sequence.

- Pass one metric per `observe()` call. Use monotonic milliseconds for samples, disconnects and rendering. Keep UTC separate for tracks. A missing field in a packet leaves that metric alone. Pass `std::nullopt` to invalidate it explicitly. Render missing values as a dash and a measured zero as zero.
- The latest reading wins per metric. Older timestamps and nonfinite values are rejected. Equal timestamps follow arrival order. Future readings stay hidden until the clock catches up.
- Speed, grade, cadence and power expire at age 3,000 ms. This assumes a sample roughly every second. Revisit after measuring actual update intervals. Speed enters in m/s and leaves in km/h.
- `radio_lost(at)` clears cadence, power, both gears and battery. Each needs a fresh observation to return. Gear and battery can remain unchanged for minutes, so they depend on explicit link loss. Route fields and shift count persist until updated or invalidated.
- Pass current elapsed milliseconds and distance in metres to `view()` on every render. The ride recorder owns these totals. Radio loss leaves them alone. GPS fix loss requires explicit speed invalidation and a separate decision about distance integration.

The existing ESP-IDF serial example is separate from the compiled [Arduino Feather adapter](feather.md). Keep the 240 × 135 display and buttons behind board-specific code. The HTML demo is a behavioral reference.

For the later power test, a 2500 mAh cell at 80% usable capacity permits about 100 mA average at the battery for 20 h. Measure on the battery side with GPS, logging, BLE and realistic daylight brightness active. A USB current reading at 5 V is not equivalent. Log sleep and ride modes separately.
