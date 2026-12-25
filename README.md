# RideOS

A portable cycling computer for an ESP32. The first prototype measures ride time, distance and average speed from timestamped speed samples. The same C++ code runs on a computer and on the device.

## Run the simulator

With CMake 3.22 or newer and a C++17 compiler, run from the repository root.

```sh
cmake -S . -B build
cmake --build build
ctest --test-dir build --output-on-failure
./build/rideos_sim
```

The example rides at 18 km/h for 60 seconds, pauses for 30 seconds, then rides at 36 km/h for 60 seconds. Expect 120 active seconds, 900 meters and 27 km/h.

## Build for the device

ESP32-S3 is the provisional target. From an activated ESP-IDF environment, run these commands inside `firmware/`.

```sh
idf.py set-target esp32s3
idf.py build
idf.py -p YOUR_SERIAL_PORT flash monitor
```

The firmware prints the simulated ride to the serial console. See the [prototype plan](docs/prototype.md) for the hardware choices and first outdoor test.

## Layout

- `core/` holds the shared ride calculations and sample ride.
- `simulator/` and `firmware/` provide the two entry points.
- `tests/` checks the calculations on a desktop.
- `docs/` tracks hardware decisions and field tests.
