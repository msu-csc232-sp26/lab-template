#include "core.hpp"
#include <gtest/gtest.h>

TEST( Task2, ItMustBeReplaced )
{
    const Cell< bool > base;
    EXPECT_EQ( base.get_item( ), bool{ } );
}
