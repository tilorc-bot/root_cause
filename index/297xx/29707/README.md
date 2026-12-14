# 29707: diff() and integrate() produces cryptic outputs for SingularityFunction

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29707](https://github.com/sympy/sympy/issues/29707) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-04-22 |
| **Updated** | 2026-04-28 |

## Body

```python
b = Beam(4, E, 2*(4 - x))
b.apply_load(20, 4, -1)
R, M = symbols('R, M')
b.apply_load(R, 0, -1)
b.apply_load(M, 0, -2)
b.bc_deflection = [(0, 0)]
b.bc_slope = [(0, 0)]
b.solve_for_reaction_loads(R, M)

print(b.slope())
>> (10*x*SingularityFunction(x, 0, 0) - 10*(x - 4)*SingularityFunction(x, 4, 0))/E

print(b.deflection())
>> 5*x**2*SingularityFunction(x, 0, 0)/E - 10*Piecewise((0, Abs(x) < 4), 
(x**2*meijerg(((-1, 1), ()), ((), (-2, 0)), x/4), True))/E + 40*SingularityFunction(x, 4, 1)/E

print(diff(b.deflection(), x))
>> 5*x**2*SingularityFunction(x, 0, -1)/E + 10*x*SingularityFunction(x, 0, 0)/E - 10*Piecewise((0, Abs(x) < 4), 
(x*(meijerg(((-2, 1), ()), ((), (-2, 0)), x/4) - 2*meijerg(((-1, 1), ()), ((), (-2, 0)), x/4)) + 2*x*meijerg(((-1, 1), ()), ((), 
(-2, 0)), x/4), True))/E + 40*SingularityFunction(x, 4, 0)/E # This is slope too.
```
Context: Slope is the derivative of deflection or the integration of bending moment, when we calculate slope by integrating bending moment, we get readable output but when we determine it by differentiating deflection we get cryptic output.
