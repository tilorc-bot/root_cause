# 28078: Pylance error when multiplying symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28078](https://github.com/sympy/sympy/issues/28078) |
| **State** | open |
| **Labels** | `mypy`, `pyright`, `typing` |
| **Opened** | 2025-05-19 |
| **Updated** | 2025-05-21 |

## Body

I noticed that [`sympy.symbols`](https://docs.sympy.org/latest/modules/core.html#sympy.core.symbol.symbols) has a return type of [`Any`](https://docs.python.org/3/library/typing.html#typing.Any), presumably because it can return different types of objects like a single Symbol, list of symbols, tuple of symbols. Hoping to get more type-checking benefits, I wrote my own strongly-typed wrapper that always returns a `tuple[sympy.Symbol, ...]`:

```python
import sympy

def symbols(names: str | Iterable[str], *, cls=sympy.Symbol, **args) -> tuple[sympy.Symbol, ...]:
    result = sympy.symbols(names, cls=cls, **args)
    if isinstance(result, sympy.Symbol):
        return (result,)
    else:
        assert isinstance(result, Sequence)
        assert len(result) > 0
        assert isinstance(result[0], sympy.Symbol)
        return tuple(result)
```

But then type-checking fails immediately according to [Pylance](https://marketplace.visualstudio.com/items?itemName=ms-python.vscode-pylance):

```python
a, b = symbols("A B")
mul = a * b # Pylance error: 
# Operator "*" not supported for types "Symbol" and "Symbol"
```

Is this intended behavior? Obviously the first thing you'd want to do with most [Symbol](https://docs.sympy.org/latest/modules/core.html#sympy.core.symbol.Symbol)'s is use them to create [Expr](https://docs.sympy.org/latest/modules/core.html#sympy.core.expr.Expr) objects using operators as above.

I had hoped type hints would be officially supported, since there are type hints in the sympy source code. Is there guidance on this written anywhere?
