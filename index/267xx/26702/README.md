# 26702: `repr(Function | int)` returns results inconsistent with type name.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26702](https://github.com/sympy/sympy/issues/26702) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-06-13 |
| **Updated** | 2024-06-14 |

## Body

I've been using `sympy.Function == sympy.core.function.Function` with https://github.com/beartype/beartype for runtime type checking. It works soundless with almost all the types I have tried, but when using `Function` in a union, function's repr returns `sympy.core.function.Function` instead of plain `Function`.

You can reproduce this by:

```python
import sympy as S

print(repr(S.Function))        # prints 'Function'
print(repr(S.Function | int))  # prints 'sympy.core.function.Function | int'
```

In the latter case I think it should print `'Function | int'` instead, but I don't know why it does this while many other types in sympy do not!

The error I get actually comes from beartype, and is as follows:

```
beartype.roar.BeartypeDecorHintPep604Exception: Type hint Function inconsistent with respect to repr() strings. Since @beartype requires consistency between type hints and repr() strings, this hint is unsupported by @beartype. Consider reporting this issue to the third-party developer implementing this hint: e.g.,
	>>> repr(Function)
	Function  # <-- this is fine
	>>> repr(Function | int)
	sympy.core.function.Function | int  # <-- *THIS IS REALLY SUPER BAD*

	# Ideally, that output should instead resemble:
	>>> repr(Function | int)
	Function | int  # <-- what @beartype wants!
```

Here's a (slightly) longer repro using beartype to demonstrate the error directly:

```python
import sympy as S
from beartype import beartype
from typing import TypeAlias

MyType: TypeAlias = S.Symbol | S.MatrixSymbol | S.Function

@beartype
def fn(sym: MyType) -> str:
    return sym.name
```
