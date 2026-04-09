#include "core.hpp"
#include <gtest/gtest.h>
#include <string>

TEST( Task3, ItMustBeReplaced )
{
    const Cell< std::string > base;
    EXPECT_EQ( base.get_item( ), std::string{ } );
}
