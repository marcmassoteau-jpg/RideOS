#include "dashboard.hpp"
#include "ride.hpp"

#include <chrono>
#include <cstdio>
#include <random>
#include <string>
#include <thread>

using namespace rideos;

int main(int argc, char** argv) {
    const std::string rate = argc == 2 ? argv[1] : "0";
    if (argc > 2 || (rate != "0" && rate != "1" && rate != "5" &&
                     rate != "10" && rate != "100")) {
        std::fprintf(stderr, "Usage: rideos_replay [0|1|5|10|100]\n");
        return 2;
    }
    const int pace = std::stoi(rate);
    const auto start = std::chrono::steady_clock::now();
    std::mt19937 rng(5691);
    Dashboard display(Mode::Simulated);
    Ride ride;
    const char* events[] = {"start", "zero", "moving", "GPS lost", "no fix",
                            "GPS recovered", "BLE lost", "fresh BLE", "pause",
                            "paused", "resume", "finish"};
    for (unsigned i = 0; i < 12; ++i) {
        const Millis now = i * 1000;
        if (pace) {
            std::this_thread::sleep_until(start + std::chrono::milliseconds(now / pace));
        }
        const bool fix = i != 3 && i != 4;
        const double speed = i == 1 ? 0 : 5;
        display.observe(Metric::SpeedMps, now, fix ? std::optional<double>(speed) : std::nullopt);
        if (i == 6) display.radio_lost(now);
        else display.observe(Metric::CadenceRpm, now, 75 + rng() % 10);

        // Integrate up to explicit fix loss, then keep only the active clock running.
        if (i == 8 || i == 9 || i == 11) ride.pause(now);
        else ride.sample(now, fix ? speed : 0);
        const auto view = display.view(now, {now, ride.distance_m()});
        std::printf("%s %2u s  %-14s ", view.mode == Mode::Simulated ? "SIM" : "LIVE", i, events[i]);
        if (view.speed_kmh) std::printf("%2.0f km/h  ", *view.speed_kmh);
        else std::printf(" - km/h  ");
        if (view.cadence_rpm) std::printf("%.0f rpm", *view.cadence_rpm);
        else std::printf(" - rpm");
        std::printf("  %.0f m\n", view.totals.distance_m);
    }
    std::printf("SIM summary: 11 s elapsed, %.0f s active, %.0f m\n",
                ride.active_seconds(), ride.distance_m());
    return ride.active_seconds() == 9 && ride.distance_m() == 30 ? 0 : 1;
}
