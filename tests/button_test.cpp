#include "button.hpp"
#include "dashboard.hpp"

int main() {
    rideos::Button buttons[3];
    rideos::Dashboard display(rideos::Mode::Simulated);
    std::uint32_t now = UINT32_MAX - 15;
    unsigned events = 0;
    for (unsigned key = 0; key < 3; ++key) {
        auto& button = buttons[key];
        for (int i = 0; i < 10; ++i) {
            if (button.update(true, now) || button.update(false, now + 3) ||
                button.update(true, now + 6) || button.update(true, now + 30) ||
                !button.update(true, now + 31)) return 1;
            ++events;
            if (key == 0) display.radio_lost(events);
            if (key == 1) display.previous();
            if (key == 2) display.next();
            if (button.update(true, now + 2000) || button.update(false, now + 2001) ||
                button.update(true, now + 2005) || button.update(false, now + 2010) ||
                button.update(false, now + 2035)) return 2;
            now += 2100;
        }
    }
    return events == 30 && display.view(0, {}).page == rideos::Page::Ride ? 0 : 3;
}
