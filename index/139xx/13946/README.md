# 13946: Simplify simple non commutative expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13946](https://github.com/sympy/sympy/issues/13946) |
| **State** | open |
| **Labels** | `NonCommutative`, `simplify` |
| **Opened** | 2018-01-17 |
| **Updated** | 2019-02-27 |

## Body

Consider the following expression

```
a, b, c = sympy.symbols('a b c', commutative=False)
(a * b + a * c).simplify()
```
which returns `a * b + a * c` instead of `a * (b + c)`. Is there any reason why such simple simplifications are not performed when the symbols are not commutative? Or is there a way to force simplification in such a case?
While `collect(a)` still works, this behaviour is inconsistent with the output of `simplify` in the noncommutative scenario.

