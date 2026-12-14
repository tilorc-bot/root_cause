# 12682: Heaviside function simplification under assumptions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12682](https://github.com/sympy/sympy/issues/12682) |
| **State** | open |
| **Labels** | `assumptions`, `functions`, `simplify` |
| **Opened** | 2017-05-27 |
| **Updated** | 2019-03-07 |

## Body

It seems that, under certain conditions, SymPy (version 1.0) does not apply assumptions to the Heaviside function. If I understand correctly, an appropriate handler (e.g. `refine_Heaviside`) has not been implemented for the Heaviside function. 

```
import sympy as sp
sp.assumptions.assume.global_assumptions.clear()

""" The code below works as expected and applies the assumption to x"""
x = sp.Symbol('x', positive=True)
print(sp.Heaviside(x))
print(sp.simplify(sp.Heaviside(x)))

""" Every method in this section does not seem to provide the expected result."""
y = sp.Symbol('y')
print(
    sp.refine(
        sp.Heaviside(y),
        sp.assumptions.Q.real(y) & sp.assumptions.Q.positive(y)
    )
)
sp.assumptions.assume.global_assumptions.add(sp.assumptions.Q.real(y))
sp.assumptions.assume.global_assumptions.add(sp.assumptions.Q.positive(y))
print(sp.assumptions.assume.global_assumptions)
print(sp.Heaviside(y))
print(sp.simplify(sp.Heaviside(y), fu=True))
with sp.assumptions.assuming(sp.assumptions.Q.positive(y)):
    print(sp.assumptions.ask(sp.assumptions.Q.positive(sp.Heaviside(y))))

```
Result: 

```
1
1
Heaviside(y)
AssumptionsContext({Q.real(y), Q.positive(y)})
Heaviside(y)
Heaviside(y)
None

```

