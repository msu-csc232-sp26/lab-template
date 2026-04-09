#include "core.hpp"
#include <gtest/gtest.h>

TEST( Task1, ItMustBeReplaced )
{
    const Cell< int > base;
    EXPECT_EQ( base.get_item( ), int{ } );
}
