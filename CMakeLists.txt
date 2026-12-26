cmake_minimum_required(VERSION 3.22)
project(RideOS LANGUAGES CXX)

add_library(rideos core/ride.cpp firmware/core/dashboard.cpp)
target_include_directories(rideos PUBLIC core firmware/core)
target_compile_features(rideos PUBLIC cxx_std_17)

add_executable(rideos_sim simulator/main.cpp)
target_link_libraries(rideos_sim PRIVATE rideos)

enable_testing()
add_executable(rideos_tests tests/ride_test.cpp)
target_link_libraries(rideos_tests PRIVATE rideos)
add_test(NAME ride COMMAND rideos_tests)

add_executable(dashboard_tests tests/dashboard_test.cpp)
target_link_libraries(dashboard_tests PRIVATE rideos)
add_test(NAME dashboard COMMAND dashboard_tests)

add_executable(rideos_replay simulator/replay.cpp)
target_link_libraries(rideos_replay PRIVATE rideos)
add_test(NAME replay COMMAND rideos_replay)
add_test(NAME paced_replay COMMAND rideos_replay 100)

add_executable(button_tests tests/button_test.cpp)
target_link_libraries(button_tests PRIVATE rideos)
add_test(NAME buttons COMMAND button_tests)

option(RIDEOS_DESKTOP "Build optional LVGL/SDL2 dashboard" OFF)
if(RIDEOS_DESKTOP)
    find_package(SDL2 CONFIG REQUIRED)
    add_executable(rideos_desktop simulator/desktop.cpp)
    target_include_directories(rideos_desktop PRIVATE .tools/lvgl simulator)
    target_compile_definitions(rideos_desktop PRIVATE LV_CONF_INCLUDE_SIMPLE)
    target_link_libraries(rideos_desktop PRIVATE rideos SDL2::SDL2
        "${CMAKE_SOURCE_DIR}/build/lvgl/lib/liblvgl.a")
    add_test(NAME screenshots COMMAND rideos_desktop --capture)
    set_tests_properties(screenshots PROPERTIES ENVIRONMENT SDL_VIDEODRIVER=dummy)
endif()
