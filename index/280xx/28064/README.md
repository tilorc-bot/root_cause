# 28064: Unexpected behaviour with float constants within `sp.solve`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28064](https://github.com/sympy/sympy/issues/28064) |
| **State** | open |
| **Labels** | `Performance`, `functions`, `solvers.solve` |
| **Opened** | 2025-05-13 |
| **Updated** | 2025-05-17 |

## Body

I have setup this very simple system of equations which represent ideal gas behaviour, and I am solving for `hmass` and `smass` as unknowns (enthalpy and entropy). When choosing the value for `R` I ran into issues when using `sp.solve`.

```python
import sympy as sp

smass, hmass, umass, T, p, rhomass = sp.symbols('smass hmass umass T p rhomass')
unknowns = [T, p, rhomass, umass]

def compute_specific_heats(R, gamma):
    cp = R * gamma / (gamma - 1)
    cv = cp / gamma

    return cp, cv


def define_equations(R, gamma):
    cp, cv = compute_specific_heats(R, gamma)
    eq1 = sp.Eq(p, rhomass * R * T)  # Ideal gas law
    eq2 = sp.Eq(hmass, cp * T)  # Enthalpy
    eq3 = sp.Eq(umass, cv * T)  # Internal energy
    eq4 = sp.Eq(smass, cp * sp.log(T) - R * sp.log(p)) # Entropy relation

    return [eq1, eq2, eq3, eq4]
```

In particular:

## **This solves the system successfully**
`R` has a single decimal digit
```python
equations = define_equations(R=287.0, gamma=1.4)
sol = sp.solve(equations, unknowns, dict=True)[0]
```

## **This leaves the shell hanging silently, with no warnings or errors**
 `R` has three decimal digits
```python
equations = define_equations(R=287.078, gamma=1.4)
sol = sp.solve(equations, unknowns, dict=True)[0]
```

Am I missing something about how floats are handled? 
Using other combinations of variables as knowns (e.g. `p` and `T`) raises no issues. The problem seem to arise only when solving for `hmass` (or `umass`) in combination with `smass`.

## Details/steps to reproduce
- OS: Windows 11
- Python version: 3.12.10
- sympy version 1.14.0
- This problem is repeatable in a clean virtual environment with no other packages installed (only `sympy` and `mpmath`)


