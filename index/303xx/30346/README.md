# 30346: calculus: Cannot determine the location of extrema using solveset.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30346](https://github.com/sympy/sympy/issues/30346) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-08-26 |
| **Updated** | 2026-08-26 |

## Body

```python
x = Symbol('x')

eq = -1.30616509926855e-8*x**3 + 0.00273103448275862*x
interval = Interval(0, 264.000000000000)
maxima = maximum(eq, x, interval)
print(f"Maxima: {maxima}")
print(f"position of maxima: {solveset(Eq(eq, maxima), x, interval)}")
```
Output:
```bash
Maxima: 0.480662068965517
position of maxima: {263.999998926435}
```
It works fine, but see the #29703, in the first iteration you will have the following data and it does not work here.
```python
max_deflections = {}
        for interval, eq in eqns.items():
            maxima = maximum(eq, x, interval) # Maximum deflection in the given interval
            
            print(f"maxima: {maxima}")
            print(f"Equation: {eq}, Interval: {interval}")
            print(f"position of maxima: {solveset(Eq(eq, maxima), x, interval)}")

            maxima = list(maxima.args) if isinstance(maxima, Max) else [maxima]
            minima = minimum(eq, x, interval) # Minimum deflection in the given interval, -ve sign is just the direction of deflection, magnitude remain same.
            minima = list(minima.args) if isinstance(minima, Min) else [minima]

            from sys import exit
            exit()
```
Output:
```bash
maxima: 0.480662068965517
Equation: -1.30616509926855e-8*x**3 + 0.00273103448275862*x, Interval: Interval(0, 264.000000000000)
position of maxima: EmptySet
```
As you can see these are the same data for which solveset worked when computed seperately, but here it does not. And I am not sure if `solveset` is inconsistent or I am doing something wrong.

This inconsistency crashes the PRs which involves `maximum` and `solveset` like #29703. 
