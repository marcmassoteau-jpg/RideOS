#include "ride.hpp"

#include <cmath>
#include <cstdio>

namespace rideos {

bool Ride::advance(std::uint64_t time_ms) {
    if (time_ms < last_ms_) {
        return false;
    }
    if (running_) {
        const auto elapsed_ms = time_ms - last_ms_;
        active_ms_ += elapsed_ms;
        distance_m_ += speed_mps_ * (elapsed_ms / 1000.0);
    }
    last_ms_ = time_ms;
    return true;
}

bool Ride::sample(std::uint64_t time_ms, double speed_mps) {
    if (!std::isfinite(speed_mps) || speed_mps < 0 || !advance(time_ms)) {
        return false;
    }
    speed_mps_ = speed_mps;
    running_ = true;
    return true;
}

bool Ride::pause(std::uint64_t time_ms) {
    if (!advance(time_ms)) {
        return false;
    }
    running_ = false;
    return true;
}

double Ride::average_kmh() const {
    return active_ms_ ? distance_m_ / active_seconds() * 3.6 : 0;
}

void print_demo() {
    Ride ride;
    ride.sample(0, 5);
    ride.pause(60000);
    ride.sample(90000, 10);
    ride.pause(150000);
    std::printf("RideOS | %.0f s | %.0f m | %.1f km/h\n",
                ride.active_seconds(), ride.distance_m(), ride.average_kmh());
}

} // namespace rideos
