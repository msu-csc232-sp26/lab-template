cmake_minimum_required(VERSION 3.20)
project(DSA_Template LANGUAGES CXX)
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

include(FetchContent)
FetchContent_Declare(
        googletest
        URL https://github.com/google/googletest/archive/refs/heads/main.zip
)
FetchContent_MakeAvailable(googletest)

enable_testing()

add_library(core src/main.cpp)
target_include_directories(core PUBLIC include)

function(add_task_test task_name)
    add_executable(${task_name} tests/${task_name}/test_${task_name}.cpp)
    target_link_libraries(${task_name} gtest_main core)
    include(GoogleTest)
    gtest_discover_tests(${task_name})
endfunction()

add_task_test(task1)
add_task_test(task2)
add_task_test(task3)
