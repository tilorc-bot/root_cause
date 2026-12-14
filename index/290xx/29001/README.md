# 29001: custom expand function for DiracDelta expression with higher order

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29001](https://github.com/sympy/sympy/issues/29001) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2026-01-25 |
| **Updated** | 2026-02-13 |

## Body

### Problem

When integrating derivatives of `DiracDelta` with composite arguments, the current SymPy logic fails to simplify expressions correctly.  

For example:

```python
from sympy import symbols, DiracDelta, integrate

x = symbols('x')
integrate(DiracDelta(x**2 - 1, 1), x)
```

The above example cannot be expanded with .expand() and falls in the h = f case,


```python
 # g(x) = DiracDelta(h(x))
    if f.func == DiracDelta:
        h = f.expand(diracdelta=True, wrt=x)
        if h == f:  # can't simplify the expression
            #FIXME: the second term tells whether is DeltaDirac or Derivative
            #For integrating derivatives of DiracDelta we need the chain rule
```

For now, I have written a custom expand function that expands such higher order expressions and ran some test cases I created, are there any test cases in Sympy for this?

