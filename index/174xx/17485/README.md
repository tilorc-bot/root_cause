# 17485: expression fails with InconsistentAssumptions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17485](https://github.com/sympy/sympy/issues/17485) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2019-08-22 |
| **Updated** | 2019-08-22 |

## Body

Same error as in #13298 but I have not determined if the origin is the same. The following expression is what remains of what was a larger expression. This more-minimal failing example will generate an InconsistentAssumptions error about 1/4 of the time and the inconsistency is in the imaginary attribute of something:

```python
Piecewise((nan, ITE(ceiling(oo/c) <= 0, True, ITE(c > 0, False, ITE(c > 0,  (oo*c <= 0) , True)))))
...
sympy.core.facts.InconsistentAssumptions: {
        algebraic: False,
        commutative: True,
        complex: False,
        composite: False,
        even: False,
        extended_negative: None,
        extended_positive: None,
        extended_real: None,
        finite: None,
        imaginary: False,
        infinite: None,
        integer: False,
        irrational: False,
        negative: False,
        nonnegative: False,
        nonpositive: False,
        nonzero: False,
        odd: False,
        positive: False,
        prime: False,
        rational: False,
        real: False,
        transcendental: False,
        zero: False}, imaginary=True
```
When it passes it gives
```python
Piecewise((nan, c <= 0))
```
