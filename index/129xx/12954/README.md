# 12954: Function.is_commutative based on arguments

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12954](https://github.com/sympy/sympy/issues/12954) |
| **State** | open |
| **Labels** | `NonCommutative`, `functions` |
| **Opened** | 2017-07-12 |
| **Updated** | 2020-01-03 |

## Body

Currently, the commutativity of a function is determined by the arguments which is probably a bad idea since one might return a non-commutative expression from a function which accepts commutative arguments.

Current behavior:

```
>>> f = Function('f')
>>> A = Symbol('A', commutative=False)
>>> assert f(1).is_commutative
>>> assert f(A).is_commutative is False
>>> assert f(1, A).is_commutative is False
```

See also #12945
