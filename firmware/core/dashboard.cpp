#include "dashboard.hpp"

#include <cmath>

namespace rideos {
namespace {

constexpr Millis periodic_timeout_ms = 3000;

bool periodic(Metric metric) {
    return metric == Metric::SpeedMps || metric == Metric::CadenceRpm ||
           metric == Metric::PowerWatts || metric == Metric::GradePercent;
}

} // namespace

void Dashboard::next() {
    switch (page_) {
        case Page::Ride: page_ = Page::Drivetrain; break;
        case Page::Drivetrain: page_ = Page::Climb; break;
        case Page::Climb: page_ = Page::Ride; break;
    }
}

void Dashboard::previous() {
    switch (page_) {
        case Page::Ride: page_ = Page::Climb; break;
        case Page::Climb: page_ = Page::Drivetrain; break;
        case Page::Drivetrain: page_ = Page::Ride; break;
    }
}

bool Dashboard::observe(Metric metric, Millis at, std::optional<double> value) {
    const auto index = static_cast<std::size_t>(metric);
    if (index >= readings_.size() || at < readings_[index].at) {
        return false;
    }
    if (value && !std::isfinite(*value)) {
        return false;
    }
    readings_[index] = {at, value};
    return true;
}

void Dashboard::radio_lost(Millis at) {
    for (const auto metric : {Metric::CadenceRpm, Metric::PowerWatts, Metric::FrontTeeth,
                              Metric::RearTeeth, Metric::BatteryPercent}) {
        observe(metric, at, std::nullopt);
    }
}

std::optional<double> Dashboard::read(Metric metric, Millis now) const {
    const auto& reading = readings_[static_cast<std::size_t>(metric)];
    if (now < reading.at || (periodic(metric) && now - reading.at >= periodic_timeout_ms)) {
        return std::nullopt;
    }
    return reading.value;
}

DashboardView Dashboard::view(Millis now, Totals totals) const {
    auto speed = read(Metric::SpeedMps, now);
    if (speed) {
        *speed *= 3.6;
    }
    return {page_, mode_, totals, speed,
            read(Metric::CadenceRpm, now), read(Metric::PowerWatts, now),
            read(Metric::FrontTeeth, now), read(Metric::RearTeeth, now),
            read(Metric::BatteryPercent, now), read(Metric::GradePercent, now),
            read(Metric::ToCrestMetres, now), read(Metric::AscentMetres, now),
            read(Metric::Shifts, now)};
}

} // namespace rideos
