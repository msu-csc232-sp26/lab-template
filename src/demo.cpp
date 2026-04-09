/**
 * CSC232 - Data Structures
 * Missouri State University, Spring 2026
 *
 * @file    demo.cpp
 * @author  Jim Daehn <jdaehn@missouristate.edu>
 * @brief   TODO: Fill me accordingly
 * @version 1.0.0
 * @date    4/8/26
 *
 * @copyright Copyright (c) 2026 James R. Daehn
 */

#include "core.hpp"
#include <cstdlib>
#include <iostream>

auto main( ) -> int
{
    static constexpr auto MAGIC_NUMBER{ 420 };
    Cell cell{ MAGIC_NUMBER };

    std::cout << MAGIC_NUMBER << std::endl;
    std::cout << cell.get_item( ) << std::endl;

    return EXIT_SUCCESS;
}
