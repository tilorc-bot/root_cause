# 19097: Solving for non-commutative symbols behaves weirdly in some cases.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19097](https://github.com/sympy/sympy/issues/19097) |
| **State** | open |
| **Labels** | `NonCommutative`, `solvers` |
| **Opened** | 2020-04-09 |
| **Updated** | 2020-04-11 |

## Body

Examples below

```
>>> import sympy as sp
>>>
>>> a, b, p, q = sp.symbols('a b p q', commutative=False)
>>> sp.solve(b * p * a - p - q, p)  # Answer below seems to assume bpa = bap
[-(1 - b*a)**(-1)*q]
>>> sp.solve(a*b+b*a,a)  # a=0 should solve it
[]
```

_Originally posted by @ggleizer in https://github.com/sympy/sympy/issues/12258#issuecomment-608432540_

One of the answers to the original post is that 0 is not a valid solution because it is commutative. I agree that 0 commutes with every other symbol in a non-commutative field, but it's still generally there. My expectation when using non-commutative symbols is that the solver does not assume symbols can commute, but not that it cannot assume a value that commutes. E.g., if I think of these symbols as matrices, the only solution to AB+BA=0 for any B is the zero matrix.
