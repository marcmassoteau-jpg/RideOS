# RideOS
A compact road computer for a Scott Addict 30 with Shimano 105 Di2. RideOS includes a portable C++17 dashboard, a separate browser mockup and an engineering notebook. Hardware tests are pending.

**Try it in two minutes.** Open [the demo](sim/index.html) directly in a browser. Press Next twice, return to Ride and simulate a dropout. Numbers are fictional. The three views explore what is worth a glance on the road.

## Project handbook

| When you want to… | Open |
|---|---|
| Resume after a break | [Current state and next task](STATUS.md) |
| Start on a Mac or another machine | [Setup and handoff](docs/setup.md) |
| Prepare the Feather bench | [R02 board and button tests](docs/feather.md) |
| Give the first task to Codex | [Kickoff prompt](KICKOFF.md) |
| Decide what belongs in the first release | [Product brief](docs/product.md) |
| Order hardware | [Shopping guide](hardware/buy.md) · [Parts CSV](hardware/bom.csv) |
| Change boards without rewriting the app | [Architecture](docs/architecture.md) |
| Test Shimano support | [Di2 experiment](docs/di2.md) |
| Plan a weekend session | [Backlog](docs/backlog.md) |
| Record a result | [Bench log](docs/bench.md) · [Decisions](docs/decisions.md) |
| Audit existing work | [References](docs/references.md) |

## Run the host checks

From the project root, run `sh tests/run.sh` with Python 3, Node.js, CMake 3.22+ and a C++17 compiler. The same command runs in GitHub Actions. It checks the handbook, BOM, browser behavior, ride calculations and dashboard. The browser mockup runs its own JavaScript.

Run `./build/host/rideos_sim` for the original ride calculator example. It simulates 60 seconds at 18 km/h, a 30-second pause and 60 seconds at 36 km/h. Expect 120 active seconds, 900 m and 27 km/h.

The [dashboard](firmware/core/dashboard.hpp) accepts timestamped observations and ride totals. The [existing ESP-IDF entry point](firmware/main/main.cpp) prints the ride example over serial. See [architecture](docs/architecture.md) and [the Feather guide](docs/feather.md) for the compiled Arduino adapter.

## Synthetic ride

After the host checks, run `build/host/rideos_replay 5`. Choose 1, 5, 10 or 100
for a playback multiplier, or omit it for unpaced playback. All fields are synthetic.
Expect 11 seconds elapsed, 9 active and 30 m. See [verification](docs/verification.md).

## RideOS Lab

[Interactive model and GPIO tests](lab/README.md) · [Engineering dossier](lab/RideOS.pdf)

## R5

[Fit prototype, assumptions and cost model](lab/r5/README.md) · [Offline calculator](lab/r5/R5.html)
