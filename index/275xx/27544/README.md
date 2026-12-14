# 27544: (in)equality for Idx with range values fails to resolve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27544](https://github.com/sympy/sympy/issues/27544) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-02-01 |
| **Updated** | 2025-02-03 |

## Body

It has been a while since I've been around here, but thought I'd play around with sympy a bit again and I encountered this:

```python
import sympy as sym
N= sym.Symbol('N', nonzero=True, integer=True)
a, b, c, d = sym.symbols('a, b, c, d', cls=sym.Idx, range=N)
x = sym.IndexedBase('x')

deriv = sym.Function('f')(x[a,b]).diff(x[c,d])
deriv
```

![Image](https://github.com/user-attachments/assets/51ce78bd-a1ba-4b2a-b39b-21a4215effc6)

```python
sym.Sum(deriv, a,b).doit()
```

![Image](https://github.com/user-attachments/assets/75e3ca57-0863-4798-b042-38ed2f2abd35)

I think the result is correct, but the inequality `N >= d + 1` should be `True` since `d` ranges from `0` to `N-1`.

Am I misunderstanding something?
Is there some obvious way to recognize this pattern to drop the piecewise nodes?
Should sympy do this automatically?
