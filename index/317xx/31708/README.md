# 31708: srepr of AccumBounds prints a name that is not in the sympy namespace

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31708](https://github.com/sympy/sympy/issues/31708) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-12-11 |
| **Updated** | 2026-12-11 |

## Body

`srepr` is documented as producing a string that can be evaluated back to the
original object: `sympy/printing/repr.py` opens with "returns a string so that
the relation eval(srepr(expr))=expr holds in an appropriate environment", and
`sympy/printing/tests/test_repr.py` states that the environment is the scope of
`from sympy import *`.

`AccumulationBounds` is exported under the alias `AccumBounds`, and
`ReprPrinter` has no `_print_AccumulationBounds`, so the object falls through to
the generic fallback and prints under its class name, which that namespace does
not define:

```python
>>> from sympy import *
>>> b = AccumBounds(-1, 1)
>>> srepr(b)
'AccumulationBounds(Integer(-1), Integer(1))'
>>> eval(srepr(b))
Traceback (most recent call last):
  ...
NameError: name 'AccumulationBounds' is not defined
```

Going through `sympify` is worse, because nothing is raised. The name becomes an
undefined function and the result compares unequal to the original:

```python
>>> srepr(S(srepr(b)))
"Function('AccumulationBounds')(Integer(-1), Integer(1))"
>>> S(srepr(b)) == b
False
```

`StrPrinter` already prints the alias (`sympy/printing/str.py`, line 277), so
`str` round-trips where `srepr` does not:

```python
>>> S(str(b)) == b
True
```

This is reachable without naming the class at all, since `limit` returns these
bounds:

```python
>>> x = Symbol('x')
>>> limit(sin(1/x), x, 0)
AccumBounds(-1, 1)
```

`srepr` prints two other names that `from sympy import *` does not provide:
`ExprCondPair` inside `Piecewise`, and `FourierSeries`. Both raise `NameError`
under `eval`. `Piecewise` happens to survive `sympify` because
`Piecewise.__new__` does `ExprCondPair(*getattr(ec, 'args', ec))`, so the
undefined function is unwrapped by its args; `test_S_srepr_is_identity` in
`sympy/functions/elementary/tests/test_piecewise.py` passes for that reason.
Those look like a different decision (a printer change for the pair, or an
export for the series), so this report is only about AccumBounds.
