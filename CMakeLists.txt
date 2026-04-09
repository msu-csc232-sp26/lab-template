cmake_minimum_required(VERSION 3.20)
project(lab-template LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

include(FetchContent)

FetchContent_Declare(
        googletest
        URL https://github.com/google/googletest/archive/refs/heads/main.zip
        DOWNLOAD_EXTRACT_TIMESTAMP TRUE
)

FetchContent_MakeAvailable(googletest)

# Enable testing & load GoogleTest ONCE, globally
enable_testing()
include(GoogleTest)

add_library(core INTERFACE)
target_include_directories(core INTERFACE include src)

function(add_task_test task_name)
    add_executable(${task_name}
            tests/${task_name}/test_${task_name}.cpp
    )
    target_link_libraries(${task_name}
            PRIVATE
            GTest::gtest_main
            core
    )
    # Reliable test discovery
    gtest_discover_tests(${task_name})
endfunction()

add_task_test(task1)
add_task_test(task2)
add_task_test(task3)
