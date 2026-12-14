# 24530: Assumption cannot detect condition correctly when used with negative value

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24530](https://github.com/sympy/sympy/issues/24530) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-01-15 |
| **Updated** | 2023-09-13 |

## Body

This program works:

```python
from sympy import assuming, Q, ask, Symbol

a = Symbol("a")
b = Symbol("b")
d = Symbol("d")

# a, b, d ∈ ℤ
# d > 0
facts = Q.integer(a), Q.integer(b), Q.integer(d), Q.positive(d)

with assuming(*facts):
    # d != 0
    assert not ask(Q.zero(d))
    # d > 0
    assert ask(Q.positive(d))
    # b^2 >= 0
    assert ask(Q.nonnegative(b**2))

    # d b^2 >= 0
    assert ask(Q.nonnegative(d*b**2))
```

But when I make d negative and do the opposite checks, then it fails.

```python
from sympy import assuming, Q, ask, Symbol

a = Symbol("a")
b = Symbol("b")
d = Symbol("d")

# a, b, d ∈ ℤ
# d < 0
facts = Q.integer(a), Q.integer(b), Q.integer(d), Q.negative(d)

with assuming(*facts):
    # d != 0
    assert not ask(Q.zero(d))
    # -d > 0
    assert ask(Q.positive(-d))
    # b^2 >= 0
    assert ask(Q.nonnegative(b**2))

    # -d b^2 >= 0
    # This is None!
    print(ask(Q.nonnegative(-d*b**2)))
```

I also tried the latest git and release.
