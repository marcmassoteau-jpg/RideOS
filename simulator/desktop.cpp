#include "dashboard.hpp"
#include <lvgl.h>
#include <SDL.h>
#include <array>
#include <cstdio>
#include <string>

namespace {
constexpr int width = 240, height = 135;
std::array<unsigned, width * height> pixels;
bool clipped = false;

void label(const std::string& text, int x, int y, unsigned color, bool large = false) {
    auto* item = lv_label_create(lv_screen_active());
    lv_label_set_text(item, text.c_str());
    lv_obj_set_pos(item, x, y);
    lv_obj_set_style_text_color(item, lv_color_hex(color), 0);
    if (large) lv_obj_set_style_text_font(item, &lv_font_montserrat_24, 0);
    lv_obj_update_layout(item);
    if (lv_obj_get_x2(item) >= width || lv_obj_get_y2(item) >= height) clipped = true;
}

std::string number(std::optional<double> value) {
    return value ? std::to_string(static_cast<int>(*value)) : "-";
}

void draw(const rideos::DashboardView& v, const std::string& state) {
    auto* screen = lv_screen_active();
    lv_obj_clean(screen);
    lv_obj_set_style_bg_color(screen, lv_color_hex(0x101c28), 0);
    constexpr unsigned accent = 0x6fefc4, white = 0xf8fafc;
    label(v.mode == rideos::Mode::Simulated ? "SIM" : "LIVE", 10, 8, accent);
    label(state, 95, 8, 0xffbf61);
    switch (v.page) {
        case rideos::Page::Ride:
            label(number(v.speed_kmh) + " km/h", 10, 36, white, true);
            label(number(v.cadence_rpm) + " rpm", 10, 75, accent);
            break;
        case rideos::Page::Drivetrain:
            label(number(v.front_teeth) + " x " + number(v.rear_teeth), 10, 36, white, true);
            label("Di2 battery  " + number(v.battery_percent) + "%", 10, 75, accent);
            break;
        case rideos::Page::Climb:
            label(number(v.grade_percent) + "% grade", 10, 36, white, true);
            label(number(v.ascent_m) + " m climbed", 10, 75, accent);
            break;
    }
    label(std::to_string(v.totals.elapsed_ms / 1000) + " s     " +
          number(v.totals.distance_m) + " m", 10, 106, white);
    lv_refr_now(nullptr);
}
}

int main(int argc, char** argv) {
    using namespace rideos;
    const bool capture = argc == 2 && std::string(argv[1]) == "--capture";
    if (SDL_Init(SDL_INIT_VIDEO)) return 1;
    auto* window = SDL_CreateWindow("RideOS SIM", SDL_WINDOWPOS_CENTERED,
        SDL_WINDOWPOS_CENTERED, width * 3, height * 3, capture ? SDL_WINDOW_HIDDEN : 0);
    if (!window) return 2;
    auto* surface = SDL_CreateRGBSurfaceWithFormatFrom(pixels.data(), width, height,
        32, width * 4, SDL_PIXELFORMAT_XRGB8888);
    if (!surface) return 3;
    lv_init();
    auto* display = lv_display_create(width, height);
    lv_display_set_buffers(display, pixels.data(), nullptr, sizeof pixels, LV_DISPLAY_RENDER_MODE_FULL);
    lv_display_set_flush_cb(display, [](lv_display_t* d, const lv_area_t*, uint8_t*) {
        lv_display_flush_ready(d);
    });
    Dashboard dashboard(Mode::Simulated);
    dashboard.observe(Metric::AscentMetres, 0, 612);
    bool lost = false;
    const char* states[] = {"normal", "stale", "paused", "low battery", "recovery", "gears", "climb"};
    for (int frame = 0; ; ++frame) {
        const Millis now = frame * 4000ULL;
        if (capture && frame >= 5) dashboard.next();
        if (!capture || frame != 1) {
            dashboard.observe(Metric::SpeedMps, now, 5);
            dashboard.observe(Metric::GradePercent, now, 4);
        }
        if (lost) dashboard.radio_lost(now);
        else if (!capture || frame != 1) {
            dashboard.observe(Metric::CadenceRpm, now, 84);
            dashboard.observe(Metric::FrontTeeth, now, 50);
            dashboard.observe(Metric::RearTeeth, now, 17);
            dashboard.observe(Metric::BatteryPercent, now, capture && frame == 3 ? 8 : 72);
        }
        draw(dashboard.view(now, {120000, 900}), capture ? states[frame] : lost ? "BLE lost" : "connected");
        if (clipped) return 4;
        if (capture) {
            if (SDL_SaveBMP(surface, (std::string(states[frame]) + ".bmp").c_str())) return 5;
            if (frame == 6) break;
            continue;
        }
        if (SDL_BlitScaled(surface, nullptr, SDL_GetWindowSurface(window), nullptr) ||
            SDL_UpdateWindowSurface(window)) return 6;
        SDL_Event e;
        if (!SDL_WaitEvent(&e) || e.type == SDL_QUIT) break;
        if (e.type != SDL_KEYDOWN || e.key.repeat) continue;
        switch (e.key.keysym.sym) {
            case SDLK_ESCAPE: goto done;
            case SDLK_LEFT: dashboard.previous(); break;
            case SDLK_RIGHT: dashboard.next(); break;
            case SDLK_SPACE: lost = !lost; break;
        }
    }
done:
    lv_deinit();
    SDL_FreeSurface(surface);
    SDL_DestroyWindow(window);
    SDL_Quit();
}
