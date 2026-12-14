# 23284: Equation with `e**(t**1.1)` fails to solve for t

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23284](https://github.com/sympy/sympy/issues/23284) |
| **State** | open |
| **Labels** | `solvers.solve`, `solvers.solveset` |
| **Opened** | 2022-03-24 |
| **Updated** | 2022-04-08 |

## Body

Full repro

```python3
t = Symbol("t")
eq = Eq(1 - 0.8, exp(Mul(Integer(-1), Float('6.7784905546796565e-6', precision=53), Pow(t, Float('1.1000000000000001', precision=53)))))
solve(eq, t)
solveset(eq, t)
```

On sympy 1.8

`solve` does not return, it just keeps running. `solveset` does find a solution:

```
ConditionSet(Symbol('t'), Equality(Add(Float('-0.19999999999999996', precision=53), exp(Mul(Integer(-1), Float('6.7784905546796565e-6', precision=53), Pow(Symbol('t'), Float('1.1000000000000001', precision=53))))), Integer(0)), Complexes)
```

However, when restricted to `domain=S.Reals`, it fails.

On sympy 1.10.1:

`solve` does not return, it just keeps running. `solveset` does returns a solution: 

(same as 1.8)
```
ConditionSet(Symbol('t'), Equality(Add(Float('-0.19999999999999996', precision=53), exp(Mul(Integer(-1), Float('6.7784905546796565e-6', precision=53), Pow(Symbol('t'), Float('1.1000000000000001', precision=53))))), Integer(0)), Complexes)
```

when `solveset` is restricted to `domain=S.Reals`

```
ConditionSet(Symbol('t'), Equality(Add(Pow(Symbol('t'), Float('1.1000000000000001', precision=53)), Float('-237433.08328769379', precision=53)), Integer(0)), Reals)
```
