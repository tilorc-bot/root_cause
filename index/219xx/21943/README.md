# 21943: Comparison of Union of sets with identical srepr is False

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21943](https://github.com/sympy/sympy/issues/21943) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-08-25 |
| **Updated** | 2021-08-25 |

## Body

From #21925
```
def test_issue_13396():
    expr = -2*y*exp(-x**2 - y**2)*Abs(x)
    # The second part may be empty
    sol = Union(FiniteSet(Integer(0)), Intersection(S.Reals, FiniteSet(Pow(Add(Mul(Integer(-1),
                Pow(x, Integer(2))), zoo), Rational(1, 2)), Mul(Integer(-1),
                 Pow(Add(Mul(Integer(-1), Pow(x, Integer(2))), zoo), Rational(1, 2))))))

    # Direct comparison does not work
    assert srepr(solveset(expr, y, domain=S.Reals)) == srepr(sol)
    # Original issue was TypeError
```
The following comparison gives `True`, but comparing the result and `sol` directly gives `False`
