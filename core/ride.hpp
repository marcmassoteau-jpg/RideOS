#pragma once

#include <cstdint>

namespace rideos {

class Ride {
public:
    // Supply monotonic milliseconds at every speed change and at pause or finish.
    bool sample(std::uint64_t time_ms, double speed_mps);
    bool pause(std::uint64_t time_ms);

    double distance_m() const { return distance_m_; }
    double active_seconds() const { return active_ms_ / 1000.0; }
    double average_kmh() const;

private:
    bool advance(std::uint64_t time_ms);

    std::uint64_t last_ms_ = 0;
    std::uint64_t active_ms_ = 0;
    double distance_m_ = 0;
    double speed_mps_ = 0;
    bool running_ = false;
};

void print_demo();

} // namespace rideos
