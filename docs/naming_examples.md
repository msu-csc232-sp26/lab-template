## Before/After Naming Examples

These examples show how clearer naming improves readability **without changing behavior**.

## 1. Variables

### ❌ Before (unclear, abbreviated)

```c++
int n;
int sz;
Node* p;
```

Problems:

* Meaning is unclear
* Abbreviations require guesswork
* Course rules require variable names to be at least 3 characters in length

### ✅ After (snake_case, descriptive)

```c++
int node_count;
int stack_size;
Node* current_node;
```

* Easier to understand without comments
* Matches `snake_case` rule for variables

## 2. Functions

### ❌ Before (vague or abbreviated)

```c++
void f( int x );
bool chk( );
Node* fn( int k );
```

Problems:

* Function purpose is unclear
* Names do not communicate intent

### ✅ After (snake_case, verb‑based)

```c++
void push( int value );
bool is_empty( );
Node* find_node( int key );
```

* Functions read like actions
* Boolean functions read naturally

## 3. Classes and Structs

### ❌ Before (wrong casing, unclear role)

```c++
class stack
{
};
```

Problems:

* Looks like a variable
* Hard to distinguish from functions

### ✅ After (PascalCase for types

```c++

class Stack
{
};
```

* Clearly a type
* Matches class naming rules

## 4. Namespaces

### ❌ Before (mixed or capitalized)

```c++
namespace DataStructures
{
}
```

Problems:

* Inconsistent with standard library
* Looks like a class name

### ✅ After (snake_case)

```c++
namespace data_structures
{
}
```

## 5. Enum classes

### Enum Type

#### ❌ Before (lowercase type name)

```c++
enum class traversal
{
    preorder,
    inorder,
    postorder
};
```

Problems:

* Enum type does not look like a type
* Values are hard to distinguish from variables

#### ✅ After (PascalCase enum + values)

```c++
enum class TraversalOrder
{
    PreOrder,
    InOrder,
    PostOrder
};
```

* Enum class reads like a type
* Values are clear and scoped

## 6. Data Members (Class Variables)

### ❌ Before (no distinction from locals)

```c++
class Stack
{
private:
    Node* top;
    int size;
};
```

Problem:

* Easy to confuse members with local variables
* Shadowing bugs are more likely

### ✅ After (snake_case + underscore suffix)

```c++
class Stack
{
private:
    Node* top_;
    int size_;
};
```

* Instantly recognizable as data members
* Matches clang‑tidy rules

## 7. Local Variables vs Data Members

### ❌ Before (confusing shadowing)

```c++
class Stack
{
private:
    int size;

public:
    void set_size( int size )
    {
        size = size;
    }
};
```

Bug:

* Assigns parameter to itself

### ✅ After (clear distinction)

```c++
class Stack
{
private:
    int size_;

public:
    void set_size( int size )
    {
        size_ = size;
    }
};
```

* Bug disappears
* Naming prevents mistakes

## 8. Template Parameters

### ❌ Before (single-letter, unclear)

```c++
template < typename T >
class Stack
{
};
```

Problem:

* `T` does not explain its role

### ✅ After (PascalCase, descriptive)

```c++
template < typename ItemType >
class Stack
{
};
```

* Clear intent
* Easier to read and discuss

## 9. Macros

### ❌ Before (looks like a variable)

```c++
#define maxSize 100
```

Problem:

* Looks like a variable or constant
* Easy to misuse

### ✅ After (ALL_CAPS)

```c++
#define MAX_SIZE 100
```

* Stands out immediately
* Signals “this is a macro”

## 10. Combined Example

### ❌ Before (hard to scan)

```c++
namespace DS
{
    class stack
    {
        Node* t;
        int s;

    public:
        bool chk( );
        void push( int x );
    };
}
```

### ✅ After (consistent and readable)

```c++
namespace data_structures
{
    class Stack
    {
    public:
        bool is_empty( );
        void push( int value );

    private:
        Node* top_;
        int size_;
    };
}
```

* Structure is obvious
* Roles are clear
* Easy to reason about

## Final Takeaway

> **Good naming makes code readable without explanation**.

Before/after improvements:

* Do not change logic
* Do not change performance
* Dramatically improve clarity

This is why naming conventions matter.