#include "ride.hpp"
#include "dashboard.hpp"
#include <cstdio>

extern "C" void app_main() {
    using namespace rideos;
    Dashboard dashboard(Mode::Simulated);
    Ride ride;
    for (unsigned i = 0; i <= 6; ++i) {
        const Millis time = 1000 * i;
        const bool fix = i != 2 && i != 3;
        ride.sample(time, fix ? 5 : 0);
        dashboard.observe(Metric::SpeedMps, time, fix ? std::optional<double>(5) : std::nullopt);
        if (i == 4) dashboard.radio_lost(time);
        else dashboard.observe(Metric::CadenceRpm, time, 75);
        const auto view = dashboard.view(time, {time, ride.distance_m()});
        // Negative sentinel means missing, only in this synthetic UART format.
        std::printf("RIDE_SIM %u %.0f %.0f %.0f\n", i, view.speed_kmh.value_or(-1),
                    view.cadence_rpm.value_or(-1), view.totals.distance_m);
    }
    print_demo();
}
