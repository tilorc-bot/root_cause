# 27354: Add a new symbols function with well defined types

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27354](https://github.com/sympy/sympy/issues/27354) |
| **State** | open |
| **Labels** | `core`, `mypy`, `pyright` |
| **Opened** | 2024-12-08 |
| **Updated** | 2024-12-10 |

## Body

There was previous discussion about this in the PR gh-23181 (CC @eagleoflqj). I also have a related PR gh-27353.

The `symbols` function is impossible to use for downstream code that wants to use static typing. There are three basic problems that prevent it from working properly:

Firstly symbols returns different types depending on the value (rather than the type) of the string argument:
```python
In [1]: type(symbols('x, y'))
Out[1]: tuple

In [2]: type(symbols('x'))
Out[2]: sympy.core.symbol.Symbol
```
This makes it impossible to infer the types in the most common usage of the `symbols` function. The reason this is done is so that you can do:
```python
x = symbols('x')
x, y = symbols('x, y')
```
Otherwise you would need something like this for a single symbol:
```python
[x] = symbols('x')
x, = symbols('x')
```
Of course there is no reason why you need to use `symbols` for a single symbol but that usage is widespread including in the sympy codebase itself.

The second problem with symbols is that it can be used to create other types e.g.:
```python
f, g, h = symbols('f, g, h', cls=Function)
```
In principle this should be understandable to a type checker and I can write type annotations that pyright will understand but I have not succeeded in getting anything that mypy will understand if there is a default value `cls=Symbol`. Trying to make this work would be quite disruptive to users because it would end up meaning that they get errors from mypy any time they use the symbols function.

The third problem is just that it does all kinds of weird stuff like:
```python
In [7]: symbols(['x:3', 'y', 'z', [[['Q:2:2', 'z']]]])
Out[7]: [(x₀, x₁, x₂), y, z, [[[(Q₀₀, Q₀₁, Q₁₀, Q₁₁), z]]]]
```

In the PR gh-27353 I have added an overload that says that when using the parameter `seq=True` the return type will always be a tuple of Symbol:
```python
x, y, z = symbols('x, y, z', seq=True)
```
That makes is possible for both pyright and mypy to infer the types and can be used in downstream codebases that depend on sympy since it works with older sympy versions and can be understood by a type checker. I also used that in the sympy.abc module so that the symbols there have inferred types.

Using `seq=True` like this solves problem 1 because the type is unambiguous but it ignores problem 2 by assuming that it is always Symbol and it also ignores the weird types in problem three but I think that is okay. So this isn't ideal but I think it is good as a starting point that there is at least some well-typed way of calling `symbols` for the most common usage.

The main problems with the `seq=True` approach are:

1. I don't think we really want users to have to write `seq=True` although I think some will be happy to use it if it makes type checking possible.
2. It still assumes that it is always `Symbol` so e.g. `symbols('f, g, h', cls=Function)` would be interpreted incorrectly by a type checker.

I think that the proper solution is just that we need a new function that is suitable for anyone downstream to create symbols of different types in a statically typed context. I have a demonstration here of what I have done with the overloads in gh-27353 as well as adding a new function called `symbols_type` which can be called like `symbols_type('x, y, z', Function)`:
```python
from typing import (
    reveal_type,
    TypeVar,
    Callable,
    Any,
    ParamSpec,
    Concatenate,
    overload,
    Literal,
)

from collections.abc import Iterable
from sympy import Expr, Symbol, Function, MatrixSymbol

@overload
def symbols(names: str, *, cls: Any = Symbol, seq: Literal[False] = False,
    **kwargs: bool | int,) -> Any: ...
@overload
def symbols(names: str, *, cls: Any = Symbol, seq: Literal[True],
    **kwargs: bool | int,) -> tuple[Symbol, ...]: ...

def symbols(names: str, *, cls: Any = Symbol, seq=True, **kwargs) -> Any | tuple[Symbol, ...]:
    syms = tuple(cls(name, **kwargs) for name in names.split(", "))
    if not seq and len(syms) == 1:
        return syms[0]
    else:
        return syms


T = TypeVar("T")
P = ParamSpec("P")


def symbols_type(
    names: str | Iterable[str | tuple[str, int] | tuple[str, int, int]],
    func: Callable[Concatenate[str, P], T],
    *args: P.args,
    **kwargs: P.kwargs,
) -> tuple[T, ...]:
    """Make symbols of type T.

    >>> symbols_type('x, y, z', Symbol)
    (x, y, z)
    >>> symbols_type(['x', 'y', 'z'], Symbol)
    (x, y, z)

    Symbols of different types can be made:

    >>> symbols_type('f, g, h', Function)
    (f, g, h)
    >>> symbols_type('A, B, C', MatrixSymbol, 2, 2)
    (A, B, C)

    Keyword arguments such as assumptions for Symbol can be passed:

    >>> symbols_type('a, b, c', Symbol, integer=True)
    (a, b, c)

    Multiple symbols can be generated with numbered names:

    >>> symbols_type([('x', 3), ('y', 2)], Symbol)
    (x0, x1, x2, y0, y1)
    >>> symbols_type([('x', 3, 6)], Symbol)
    (x3, x4, x5)
    """

    match names:
        case str():
            names_list = [n.strip() for n in names.split(",") for n in n.split()]
        case Iterable():
            names_list = [n for item in names for n in _parse_item(item)]
        case _:
            raise TypeError("Expecting str or iterable")

    return tuple(func(name, *args, **kwargs) for name in names_list)


def _parse_item(item: str | tuple[str, int] | tuple[str, int, int]) -> list[str]:
    """Handle e.g. ('x', 3) -> ['x0', 'x1', 'x2']"""
    match item:
        case str(name):
            return [name]
        case (str(name), int(stop)):
            return [name + str(i) for i in range(stop)]
        case (str(name), int(start), int(stop)):
            return [name + str(i) for i in range(start, stop)]
        case _:
            raise TypeError("Expected str, (str,int), or (str,int,int)")


a, b, c = symbols("a, b, c")
x, y, z = symbols("x, y, z", seq=True)
i, j, k = symbols_type("i, j, k", Symbol)
f, g, h = symbols_type("f, g, h", Function)
A, B, C = symbols_type("A, B, C", MatrixSymbol, 2, 2)

reveal_type(a)  # Any
reveal_type(x)  # Symbol
reveal_type(i)  # Symbol
reveal_type(f)  # type[AppliedUndef]
reveal_type(f(x))  # Expr
reveal_type(A)  # MatrixSymbol


if __name__ == "__main__":
    import doctest

    doctest.testmod()
```
My suggestion would be to leave the existing `symbols` function as is apart from adding hints for `seq=True` and then add a new function suitable for downstream use and also that should be mostly used throughout the sympy codebase. Here I have suggested calling the function `symbols_type` because the idea is that you pass the type of symbol that you want as the second argument. Other names like `syms` etc could be used.

Using positional arguments for the type means we can pass additional positional arguments to the symbol constructor e.g.:
```python
In [2]: A, B, C = symbols_type("A, B, C", MatrixSymbol, 2, 2)

In [3]: A.shape
Out[3]: (2, 2)
```
This is something that needs a `lambda` with `symbols`:
```python
In [5]: A, B, C = symbols("A, B, C", cls=lambda n: MatrixSymbol(n, 2, 2))
```
I don't think that it is possible with `symbols_type` to have a default argument for the type i.e. to have it default to `Symbol` without complaints from mypy. Maybe it is possible and someone else can figure that out but it is really just a deficiency in mypy because there are many ways to get pyright to understand this. For now though we could add something like `symbols_type` that has a non-optional second argument so to use it with Symbol it would be `symbols_type('x, y, z', Symbol)` or perhaps `syms('x, y, z', Symbol)`.

The implementation that I showed allows creating multiple symbols using range syntax like `symbols_type([('x', 10)], Symbol)`. I think that is better than `symbols('x:10')`  because often I want to create `n` symbols where `n` is a Python variable and it is awkward to format that into a string. I don't think that it is worth supporting any of the other cases that `symbols` handles. ultimately in more complicated cases you should just use a loop or something because the purpose of symbols is just to be convenient for the common case where all the names are spelled out.

Obviously there are many possibilities for what the name could be and what sort of options and arguments it should take but I think that many users are going to want a function that works with type checkers so we need to add something.
