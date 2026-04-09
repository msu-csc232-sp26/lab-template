cmake_minimum_required(VERSION 3.23)
project(lab-template LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

option(BUILD_DEMO "Build the demo executable" ON)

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

target_sources(core
        INTERFACE
        FILE_SET HEADERS
        BASE_DIRS include
        FILES
        include/core.hpp
        include/core.tpp
)

target_include_directories(core
        INTERFACE
        $<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}/include>
)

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

if (BUILD_DEMO)
    add_executable(demo src/demo.cpp)
    target_link_libraries(demo PRIVATE core)
endif ()
