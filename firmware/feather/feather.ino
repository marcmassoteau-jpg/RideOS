#include <Adafruit_ST7789.h>
#include "button.hpp"
#include "dashboard.hpp"

using namespace rideos;

Adafruit_ST7789 panel(TFT_CS, TFT_DC, TFT_RST);
Dashboard dashboard(Mode::Simulated);
Button keys[3];
constexpr int pins[] = {0, 1, 2};
bool lost = false;
unsigned presses = 0;
Millis uptime = 0;
uint32_t previousTick = 0;

void render() {
    if (lost) dashboard.radio_lost(uptime);
    else {
        dashboard.observe(Metric::CadenceRpm, uptime, 84);
        dashboard.observe(Metric::FrontTeeth, uptime, 50);
        dashboard.observe(Metric::RearTeeth, uptime, 17);
    }
    dashboard.observe(Metric::SpeedMps, uptime, 5);
    dashboard.observe(Metric::GradePercent, uptime, 4);
    const auto v = dashboard.view(uptime, {120000, 900});
    panel.fillScreen(ST77XX_BLACK);
    panel.setCursor(6, 5);
    panel.setTextColor(ST77XX_CYAN);
    panel.setTextSize(2);
    panel.print(lost ? "SIM   BLE LOST" : "SIM   BLE OK");
    panel.setTextColor(ST77XX_WHITE);
    panel.setCursor(6, 38);
    panel.setTextSize(3);
    switch (v.page) {
        case Page::Ride:
            panel.print(*v.speed_kmh, 0);
            panel.print(" km/h");
            panel.setCursor(6, 70);
            if (v.cadence_rpm) panel.print(*v.cadence_rpm, 0);
            else panel.print("-");
            panel.print(" rpm");
            break;
        case Page::Drivetrain:
            if (v.front_teeth && v.rear_teeth) {
                panel.print(*v.front_teeth, 0);
                panel.print(" x ");
                panel.print(*v.rear_teeth, 0);
            } else panel.print("- x -");
            break;
        case Page::Climb:
            panel.print(*v.grade_percent, 0);
            panel.print("% grade");
            break;
    }
    panel.setCursor(6, 108);
    panel.setTextSize(2);
    panel.print(static_cast<unsigned>(v.totals.elapsed_ms / 1000));
    panel.print(" s   ");
    panel.print(v.totals.distance_m, 0);
    panel.print(" m");
}

void setup() {
    Serial.begin(115200);
    pinMode(TFT_I2C_POWER, OUTPUT);
    digitalWrite(TFT_I2C_POWER, HIGH);
    pinMode(TFT_BACKLITE, OUTPUT);
    digitalWrite(TFT_BACKLITE, HIGH);
    pinMode(pins[0], INPUT_PULLUP);
    pinMode(pins[1], INPUT_PULLDOWN);
    pinMode(pins[2], INPUT_PULLDOWN);
    panel.init(135, 240);
    panel.setRotation(3);
    render();
}

void loop() {
    const uint32_t now = millis();
    uptime += now - previousTick;
    previousTick = now;
    for (unsigned i = 0; i < 3; ++i) {
        const bool down = digitalRead(pins[i]) == (i == 0 ? LOW : HIGH);
        if (!keys[i].update(down, now)) continue;
        if (i == 0) lost = !lost;
        if (i == 1) dashboard.previous();
        if (i == 2) dashboard.next();
        Serial.printf("SIM press %u D%u\n", ++presses, i);
        render();
    }
    delay(2);
}
