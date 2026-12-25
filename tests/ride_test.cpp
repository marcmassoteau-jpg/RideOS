#include "ride.hpp"

#include <cstdio>
#include <limits>

int main() {
    rideos::Ride ride;
    if (ride.average_kmh() != 0 || !ride.sample(1000, 4) ||
        !ride.sample(1500, 8) || ride.sample(1400, 2) ||
        ride.sample(1600, -1) || ride.sample(1700, std::numeric_limits<double>::quiet_NaN()) ||
        !ride.pause(2000) || !ride.pause(3000) || !ride.sample(4000, 0) ||
        !ride.pause(5000)) {
        std::puts("Unexpected sample or pause result");
        return 1;
    }

    // Half a second at each speed, then one active second stopped.
    if (ride.distance_m() != 6 || ride.active_seconds() != 2 ||
        ride.average_kmh() != 10.8) {
        std::puts("Incorrect ride totals");
        return 1;
    }
}
