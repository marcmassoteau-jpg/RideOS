cmake_minimum_required(VERSION 3.22)
project(RideOS LANGUAGES CXX)

add_library(rideos core/ride.cpp)
target_include_directories(rideos PUBLIC core)
target_compile_features(rideos PUBLIC cxx_std_17)

add_executable(rideos_sim simulator/main.cpp)
target_link_libraries(rideos_sim PRIVATE rideos)

enable_testing()
add_executable(rideos_tests tests/ride_test.cpp)
target_link_libraries(rideos_tests PRIVATE rideos)
add_test(NAME ride COMMAND rideos_tests)
