# 20003: [Suggestion] New relation design which is compatible with assumptions module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20003](https://github.com/sympy/sympy/issues/20003) |
| **State** | open |
| **Labels** | `assumptions`, `core` |
| **Opened** | 2020-08-26 |
| **Updated** | 2020-12-27 |

## Body

Equality, inequality, and every other binary relations are [finitary relation](https://en.wikipedia.org/wiki/Finitary_relation). Unary predicate, which is finitary relation as well, is implemented as `Predicate` and `AppliedPredicate` in `assumptions` module.  

I suggest that every other finitary relation can follow this design. Equality symbol, for instance, can be implemented as instance of `Relation` (just as map is being implemented as instance in #19953),  and equation can be instance of `AppliedRelation`.

Also, API between assumption module and `AppliedRelation` can be established so that both can enjoy each other's rich functionalities. Here is what I am thinking about:

```python
>>> eq = Equality() # may be implemented as singleton
>>> eq
=
>>> eqn = eq(x+1, y+1)
>>> eqn
x + 1 = y + 1
>>> srepr(eqn)
AppliedRelation(Equality(), (Add(Symbol('x'), Integer(1)), Add(Symbol('y'), Integer(1)))

>>> print(ask(eqn)) # None, since truth value cannot be determined
None
>>> with assuming(eq(x, y)):
...     print(ask(eqn)) # with assuming x = y, it is true that x+1 = y+1
True
```

Another example:

```python
>>> gt = GreaterThan()
>>> gt
>
>>> gt(y, 1)
y > 1

>>> with assuming(gt(y, 1)):
...     print(refine(sqrt((y-1)**2)))
y - 1
```

My group is planning to start working on this in next month. Before that, I would like to have some opinions and suggestions.
