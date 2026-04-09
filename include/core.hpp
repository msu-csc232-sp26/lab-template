// Copyright (c) 2026 James R. Daehn
// SPDX-License-Identifier: MIT

/// @file core.hpp
/// @brief Core functionality
///
/// This header file declares core functionality.

#pragma once

/// Example class template.
/// @tparam T the type of item stored in this Cell
/// @pre T defines a default constructor
template < typename T >
class Cell
{
public:
    /// Default initializing constructor.
    explicit Cell( const T &item = T{ } );

    /// Default virtual destructor.
    virtual ~Cell( ) = default;

    /// Item accessor.
    /// @return the item stored in this
    auto get_item( ) const -> T;

    /// Item mutator.
    /// @param item the item to place in this Cell
    auto set_item( const T &item ) -> void;

private:
    T item_{ };
};

#include "core.tpp"
