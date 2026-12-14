# 31305: [Enhancement]: Improve Expression Tree Inspector with Configurable Node Details and Depth Control

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31305](https://github.com/sympy/sympy/issues/31305) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-24 |
| **Updated** | 2026-11-25 |

## Body

### Is your feature request related to a problem? Please describe.

SymPy already provides `print_tree()`, `tree()` and `dotprint()` to inspect the internal structure of symbolic expressions.

However, inspecting deeply nested or complicated expressions can become difficult because the current tree representation provides limited control over the amount and type of information displayed.

For example:
- Large expressions can produce very long tree outputs.
- Users may want to inspect only a particular depth of an expression.
- It can be difficult to identify the argument position of individual child nodes.
- Developers may want to inspect node types, arguments and assumptions without displaying all information every time.
- There is no unified configurable interface for selecting these inspection details.

This makes debugging and understanding complex symbolic expressions less convenient, especially for new SymPy users and developers working with expression transformations.

### Describe the solution you'd like

I propose enhancing the existing expression-tree inspection functionality with configurable inspection options.

Rather than introducing a completely separate expression-tree implementation, this enhancement would build upon the existing `tree()` and `print_tree()` functionality.

Potential capabilities:

1. **Configurable Maximum Depth**

   Allow users to restrict how deeply the expression tree is displayed.

2. **Argument Position Information**

   Display the argument index of each child node to make the relationship between parent and child expressions easier to understand.

3. **Configurable Node Information**

   Allow users to choose which information is displayed for each node, such as:
   - Node class/type
   - String representation
   - Arguments
   - Assumptions

4. **Compact Inspection Mode**

   Provide a less verbose representation for large expressions, avoiding unnecessary assumption information.

5. **Improved Shared Subexpression Visibility**

   Explore whether repeated or shared subexpressions can be represented more clearly without unnecessarily duplicating large portions of the tree.

### Example of the proposed API

The following is an illustrative API proposal, not existing SymPy functionality:

```python
from sympy import symbols, sin, cos
from sympy.printing import print_tree

x, y = symbols('x y')

expr = sin(x + y) + cos(x * y)

print_tree(
    expr,
    assumptions=False,
    max_depth=2,
    show_args=True
)
```

The expected output could provide a structured representation similar to:

```text
Add
├── arg[0]: sin
│   └── arg[0]: Add
├── arg[1]: cos
│   └── arg[0]: Mul
```

The exact output format and API can be discussed and adjusted according to existing SymPy conventions.

### Expected benefits

- Makes complex symbolic expressions easier to inspect.
- Improves the debugging experience for developers.
- Helps new contributors understand SymPy's internal expression structure.
- Reduces unnecessary output when inspecting large expressions.
- Extends existing functionality without introducing an unrelated expression-tree implementation.

### Possible implementation approach

1. Review the existing implementations of `tree()`, `print_tree()` and `dotprint()`.
2. Identify which inspection capabilities can be added without duplicating existing functionality.
3. Introduce configurable options while preserving existing default behaviour.
4. Add unit tests for nested expressions, maximum depth, argument positions and different display configurations.
5. Update the relevant documentation and examples.

### Backward compatibility

Existing calls to `tree()` and `print_tree()` should continue to behave as they currently do when the new options are not provided.

### Discussion

I would appreciate feedback from the maintainers on:

- Whether these enhancements fit the existing expression-tree printing architecture.
- Which configuration options would be most useful.
- Whether this functionality should extend `print_tree()` directly or use another interface.

<img width="2238" height="2862" alt="mermaid-diagram (1)" src="https://github.com/user-attachments/assets/0a160da4-e820-400a-acf6-6205ad31efe4" />

I would be happy to work on a focused implementation based on maintainer feedback.
