# 12069: Two problems with use sets: high cpu time and incorrect answer

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12069](https://github.com/sympy/sympy/issues/12069) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2017-01-20 |
| **Updated** | 2019-06-04 |

## Body

Dev version:

```python
from sympy import *
a, b, c, d, e, f, p, q = symbols('a b c d e f p q')
U = FiniteSet(a, b, c, d, e, f, p, q)
A = FiniteSet(a, c, e, p)
B = FiniteSet(b, d, f, p)
C = FiniteSet(a, d, f, q)

Negative = lambda v: U - v

Intersection((A), (B), (C)) + Negative(Negative((A)) - Negative((B) + (C))) - Intersection((C), Negative((A)), Negative((B)))
```

```
{a, b, c, d, e, f, p} U Intersection({a, b, c, d, e, f, p}, Intersection({a, c, e, p}, {d, f} U Intersection({b}, {q})) \ {q}) U Intersection({a, c, e, p}, Intersection({d, f}, Intersection({a, c, e, p}, {d, f} U Intersection({b}, {q})) \ Intersection({d, f}, {a, c, e})) U Intersection({b}, {q}, Intersection({a, c, e, p}, {d, f} U Intersection({b}, {q})) \ Intersection({d, f}, {a, c, e}))) \ {q}

```

May be the problem concentrated in intersection code:

```python
>>> Intersection((A), (B), (C))
Intersection({a, c, e, p}, {d, f} U Intersection({b}, {q}))

%timeit Intersection((A), (B), (C))
1 loop, best of 3: 13.4 s per loop

>>> A.intersection(B)
{p} U Intersection({a, c, e}, {b, d, f})
>>>
```
