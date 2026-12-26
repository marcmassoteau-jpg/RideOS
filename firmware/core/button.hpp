#pragma once

#include <cstdint>

namespace rideos {

// The adapter supplies a normalized pressed level and the low 32 bits of millis.
class Button {
public:
    bool update(bool pressed, std::uint32_t now) {
        if (pressed != candidate_) {
            candidate_ = pressed;
            changed_ = now;
        }
        if (candidate_ == stable_ || now - changed_ < debounce_ms) return false;
        stable_ = candidate_;
        return stable_;
    }

private:
    static constexpr std::uint32_t debounce_ms = 25;
    std::uint32_t changed_ = 0;
    bool candidate_ = false;
    bool stable_ = false;
};

} // namespace rideos
