# 10991: Differentiation of Boolean expressions.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10991](https://github.com/sympy/sympy/issues/10991) |
| **State** | open |
| **Labels** | `calculus`, `logic` |
| **Opened** | 2016-04-10 |
| **Updated** | 2019-03-19 |

## Body

Differentiation of boolean expression w.r.t. propositional variables are defined. These are not implemented as of now in the `logic` module.
For a boolean formula `F` and propositional symbol `x`, derivative is defined as follows

```
Derivative(F, x) = ~((F.subs({x: True})) ^ (F.subs({x: False})))
```

That is the `Xor` of values obtained by substituting `x` as `True` and `False`. 

This is used in analysis of combinational circuits where in we check if the output from a given gate depends on one particular input or not. It may be of use in other places too.

