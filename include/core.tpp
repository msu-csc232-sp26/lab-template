#pragma once

template < typename T >
Cell< T >::Cell( const T &item ) : item_{ item }
{
    // Intentionally empty
}

template < typename T >
auto Cell< T >::get_item( ) const -> T
{
    return item_;
}

template < typename T >
auto Cell< T >::set_item( const T &item ) -> void
{
    item_ = item;
}
