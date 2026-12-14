# 27417: parse_expr() docstring function signature is not easily readable

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27417](https://github.com/sympy/sympy/issues/27417) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2024-12-30 |
| **Updated** | 2024-12-30 |

## Body

In IPython `sympy.parse_expr?` gives:

```
Signature:
sympy.parse_expr(
    s: str,
    local_dict: Optional[Dict[str, Any]] = None,
    transformations: Union[Tuple[Callable[[List[Tuple[int, str]], Dict[str, Any], Dict[str, Any]], List[Tuple[int, str]]], ...], str] = (<function lambda_notation at 0x768fb16832e0>, <function auto_symbol at 0x768fb1683250>, <function repeated_decimals at 0x768fb1683490>, <function auto_number at 0x768fb1683520>, <function factorial_notation at 0x768fb1683370>),
    global_dict: Optional[Dict[str, Any]] = None,
    evaluate=True,
)
Docstring:
Converts the string ``s`` to a SymPy expression, in ``local_dict``.

Parameters
==========

s : str
    The string to parse.

local_dict : dict, optional
    A dictionary of local variables to use when parsing.

global_dict : dict, optional
    A dictionary of global variables. By default, this is initialized
    with ``from sympy import *``; provide this parameter to override
    this behavior (for instance, to parse ``"Q & S"``).

transformations : tuple or str
    A tuple of transformation functions used to modify the tokens of the
    parsed expression before evaluation. The default transformations
    convert numeric literals into their SymPy equivalents, convert
    undefined variables into SymPy symbols, and allow the use of standard
    mathematical factorial notation (e.g. ``x!``). Selection via
    string is available (see below).

evaluate : bool, optional
    When False, the order of the arguments will remain as they were in the
    string and automatic simplification that would normally occur is
    suppressed. (see examples)
```

The combination of type hints and expanding the default tuple for `transformations` makes the signature difficult to read.

I would expect the signature to look more like:

```
Signature:
sympy.parse_expr(
    s,
    local_dict=None,
    transformations=standard_transformations,
    global_dict=None,
    evaluate=True,
)
```

Additionally, the Sphinx version of the docstring looks like:

![Image](https://github.com/user-attachments/assets/6a709b7a-4f0f-47aa-8cc6-07fa164ae153)

which is also very difficult to make sense of.
