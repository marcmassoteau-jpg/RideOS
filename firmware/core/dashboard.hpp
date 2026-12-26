#pragma once

#include <array>
#include <cstdint>
#include <optional>

namespace rideos {

enum class Page { Ride, Drivetrain, Climb };
enum class Mode { Simulated, Live };
enum class Metric {
    SpeedMps, CadenceRpm, PowerWatts, FrontTeeth, RearTeeth, BatteryPercent,
    GradePercent, ToCrestMetres, AscentMetres, Shifts, Count
};

using Millis = std::uint64_t;

struct Totals {
    Millis elapsed_ms;
    double distance_m;
};

struct DashboardView {
    Page page;
    Mode mode;
    Totals totals;
    std::optional<double> speed_kmh;
    std::optional<double> cadence_rpm;
    std::optional<double> power_watts;
    std::optional<double> front_teeth;
    std::optional<double> rear_teeth;
    std::optional<double> battery_percent;
    std::optional<double> grade_percent;
    std::optional<double> to_crest_m;
    std::optional<double> ascent_m;
    std::optional<double> shifts;
};

class Dashboard {
public:
    explicit Dashboard(Mode mode) : mode_(mode) {}

    void next();
    void previous();

    // An absent value invalidates only this metric. All times share one monotonic clock.
    bool observe(Metric metric, Millis at, std::optional<double> value);
    void radio_lost(Millis at);
    DashboardView view(Millis now, Totals totals) const;

private:
    struct Reading {
        Millis at = 0;
        std::optional<double> value;
    };

    std::optional<double> read(Metric metric, Millis now) const;

    Mode mode_;
    Page page_ = Page::Ride;
    std::array<Reading, static_cast<std::size_t>(Metric::Count)> readings_{};
};

} // namespace rideos
