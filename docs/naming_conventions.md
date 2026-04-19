# Naming Conventions for CSC232

_How to name things clearly in C++_

## 1. Why Naming Matters

Names are one of the most important parts of your code.

Good names:

* Explain _what something is_
* Reduce the need for comments
* Make bugs easier to spot
* Help others understand your thinking

> If formatting is how code looks, naming is how code speaks.

In this course, we use **consistent naming conventions** to make code easier to read, discuss, and grade.

## 2. Naming is about Communication, not Perfection

These rules are not about cleverness or creativity.

They exist so that:

* Everyone’s code looks familiar
* You can read classmates’ code easily
* Instructors and TAs can focus on logic, not interpretation

`clang‑tidy` will warn you when names don’t match the conventions.

⚠ A warning does not mean your program is “wrong” — it means _your name could be clearer or more consistent_.

## 3. The Big Picture

| Kind of Thing       | Naming Style  | Example                   |
|---------------------|---------------|---------------------------|
| Variables           | `snake_case`  | `count`, `max_size`       |
| Functions           | `snake_case`  | `push` ,`find_node`       |
| Classes / Structs   | `PascalCase`  | `Stack`, `BinaryTree`     |
| Namespaces          | `snake_case`  | `data_strutures`          |
| Enum classes        | `PascalCase`  | `Color`, `TraversalOrder` |
| Enum Values         | `PascalCase`  | `InOrder`, `PreOrder`     |
| Data Members        | `snake_case_` | `top_`, `size_`           |
| Template Parameters | `PascalCase`  | `ItemType`                |
| Macros              | `ALL_CAPS`    | `MAX_SIZE`                |

## 4. Variables

Use `snake_case`

```c++
int count;
int max_size;
Node* current_node;
```

Why?

* Easy to read
* Widely used in C++
* Matches standard library style

## 5. Functions

Use `snake_case`

```c++
void push( int value );
bool is_empty( ) const;
Node* find_node( int key );
```

Guidelines:

* Use verbs for actions (`push`, `remove`, `insert`)
* Use `is_`, `has_`, `can_` for boolean functions

## 6. Classes and Structs

Use `PascalCase`

```c++
class Stack
{
    // ...
};

struct TreeNode
{
    int value;
};
```

Why?

* Classes represent **types**
* Capitalization helps them stand out from variables and functions

## 7. Namespaces

Use `snake_case`

```c++
namespace data_structures
{
    class Stack { };
}
```

This matches:

* `std`
* `std::chrono`
* `std::ranges`

Namespaces group related code and should be short and descriptive.

## 8. Enum Classes

### Enum Type

Use `PascalCase`

```c++
enum class TraversalOrder
{
    PreOrder,
    InOrder,
    PostOrder
};
```

Enum classes are treated like types, so they follow the same naming style as classes.

### Enum Values

Use `PascalCase`

```c++
TraversalOrder order = TraversalOrder::InOrder;
```

Why not ALL_CAPS?

* Scoped enums avoid name collisions
* PascalCase is easier to read
* Avoids confusing enum values with macros

## 9. Data Members (Class Variables)

Use `snake_case` with trailing underscore (`_`)

```c++
class Stack
{
private:
    Node* top_;
    int size_;
};
```

Why the underscore?

* Makes it obvious this is a **data member**
* Helps distinguish members from local variables
* Avoids confusing bugs like shadowing

## 10. Template Parameters

Use `PascalCase`

```c++
template < typename ValueType >
class Stack
{
    // ...
};
```

Why?

* Template parameters usually represent **types**
* PascalCase emphasizes that role
* Clearer than single-letter names (T) in learning code

## 11. Macros

Use `ALL_CAPS`

Why?

* Macros are not type‑safe
* They behave differently than variables
* ALL_CAPS makes them stand out

⚠ Macros should be rare and used carefully.

## 12. Common Questions

### “Does clang‑tidy care about every name?”

It checks consistency, not creativity.

If your name clearly communicates intent and follows the style, you’re doing it right.

### “What if I don’t like snake_case or PascalCase?”

That’s okay.

Learning to follow a shared naming standard is a professional skill. Different projects use different styles.

### “Will I lose points for naming?”

Possibly — unclear or inconsistent naming can affect readability and grading.

But:

* `clang‑tidy` helps you fix issues quickly
* Most naming fixes are simple

## Final Advice

* Prefer **clarity over brevity**
* Avoid clever abbreviations
* Name things so someone else can understand them without explanation

> **Good naming is one of the strongest signs of clear thinking in code**.