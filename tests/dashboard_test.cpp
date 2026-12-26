#include "dashboard.hpp"

#include <cstdio>
#include <cstdlib>
#include <limits>

namespace {
using namespace rideos;

void check(bool passed, const char* message) {
    if (!passed) {
        std::fprintf(stderr, "Dashboard failure: %s\n", message);
        std::exit(EXIT_FAILURE);
    }
}

struct FakeClock {
    Millis now = 1000;
    Totals totals{1000, 42};

    DashboardView view(const Dashboard& dashboard) const {
        return dashboard.view(now, totals);
    }
};

void pages_and_modes() {
    FakeClock clock;
    Dashboard dashboard(Mode::Simulated);
    check(clock.view(dashboard).page == Page::Ride, "start on Ride");
    dashboard.next();
    check(clock.view(dashboard).page == Page::Drivetrain, "next to Drivetrain");
    dashboard.next();
    check(clock.view(dashboard).page == Page::Climb, "next to Climb");
    dashboard.next();
    check(clock.view(dashboard).page == Page::Ride, "forward wrap");
    dashboard.previous();
    check(clock.view(dashboard).page == Page::Climb, "backward wrap");
    dashboard.previous();
    check(clock.view(dashboard).page == Page::Drivetrain, "previous to Drivetrain");
    dashboard.previous();
    check(clock.view(dashboard).page == Page::Ride, "previous to Ride");
    check(clock.view(dashboard).mode == Mode::Simulated, "simulation label");
    check(clock.view(Dashboard(Mode::Live)).mode == Mode::Live, "live label");
}

void freshness_and_order() {
    FakeClock clock;
    Dashboard dashboard(Mode::Live);
    check(!clock.view(dashboard).cadence_rpm, "missing cadence");
    dashboard.observe(Metric::CadenceRpm, clock.now, 0);
    dashboard.observe(Metric::PowerWatts, clock.now, 214);
    check(clock.view(dashboard).cadence_rpm == 0, "real zero");
    clock.now += 2999;
    check(clock.view(dashboard).cadence_rpm == 0, "fresh before cutoff");
    dashboard.observe(Metric::PowerWatts, clock.now, 220);
    check(!dashboard.observe(Metric::PowerWatts, clock.now - 1, 180), "older sample rejected");
    check(!dashboard.observe(Metric::PowerWatts, clock.now, std::numeric_limits<double>::quiet_NaN()),
          "invalid number rejected");
    ++clock.now;
    check(!clock.view(dashboard).cadence_rpm, "expired at cutoff");
    check(clock.view(dashboard).power_watts == 220, "independent power remains fresh");
    dashboard.observe(Metric::CadenceRpm, clock.now, 89);
    check(clock.view(dashboard).cadence_rpm == 89, "recovery");
    dashboard.observe(Metric::PowerWatts, clock.now, std::nullopt);
    check(!clock.view(dashboard).power_watts && clock.view(dashboard).cadence_rpm == 89,
          "explicit missing field");
}

void dropout_and_recovery() {
    FakeClock clock;
    Dashboard dashboard(Mode::Simulated);
    dashboard.observe(Metric::FrontTeeth, clock.now, 50);
    dashboard.observe(Metric::RearTeeth, clock.now, 17);
    dashboard.observe(Metric::BatteryPercent, clock.now, 74);
    dashboard.observe(Metric::Shifts, clock.now, 187);
    clock.now += 60000;
    check(clock.view(dashboard).rear_teeth == 17, "unchanged gear stays valid");
    dashboard.observe(Metric::SpeedMps, clock.now, 5);
    dashboard.observe(Metric::CadenceRpm, clock.now, 89);
    dashboard.observe(Metric::PowerWatts, clock.now, 214);
    dashboard.observe(Metric::ToCrestMetres, clock.now, 1800);
    dashboard.observe(Metric::GradePercent, clock.now, 5.2);
    dashboard.observe(Metric::AscentMetres, clock.now, 612);
    dashboard.radio_lost(++clock.now);
    const auto lost = clock.view(dashboard);
    check(!lost.front_teeth && !lost.rear_teeth && !lost.battery_percent &&
          !lost.cadence_rpm && !lost.power_watts, "radio fields cleared");
    check(lost.speed_kmh == 18 && lost.to_crest_m == 1800 && lost.grade_percent == 5.2 &&
          lost.ascent_m == 612 && lost.shifts == 187, "GPS, route and history preserved");
    check(lost.totals.elapsed_ms == 1000 && lost.totals.distance_m == 42, "ride totals preserved");
    check(!dashboard.observe(Metric::RearTeeth, clock.now - 1, 17), "delayed packet rejected");
    clock.now += 4000;
    clock.totals.elapsed_ms += 4000;
    dashboard.observe(Metric::BatteryPercent, clock.now, 73);
    const auto recovered = clock.view(dashboard);
    check(recovered.battery_percent == 73 && !recovered.rear_teeth, "fresh fields recover individually");
    check(!recovered.speed_kmh && recovered.totals.elapsed_ms == 5000 &&
          recovered.totals.distance_m == 42, "GPS timeout leaves ride history intact");
}

} // namespace

int main() {
    pages_and_modes();
    freshness_and_order();
    dropout_and_recovery();
}
