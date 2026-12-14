# 19313: Include physical variables, equations and associated tools from essm

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19313](https://github.com/sympy/sympy/issues/19313) |
| **State** | open |
| **Labels** | `Enhancement`, `external`, `physics.units` |
| **Opened** | 2020-05-14 |
| **Updated** | 2021-09-02 |

## Body

As suggested by @asmeurer in https://github.com/sympy/sympy/issues/14741#issuecomment-627634169 , here is a separate issue to incorporate [essm](https://github.com/environmentalscience/essm/tree/master/essm) or the main components thereof, in sympy. This would create a `Variable` and an `Equation` class designed to deal with physical variables and equations, performing automated dimension checking whenever an equation is defined. A wealth of functionalities related to dimensional analysis, assumption and dependency tracking between equations, plotting etc. are already included and under active development. See the documentation for further details or https://github.com/environmentalscience/essm/blob/master/docs/examples/api_features.ipynb for examples of key features. 

Here is a simple use example:
```python
class R_mol(Variable):
    """Molar gas constant."""
    unit = joule/(kelvin*mole)
    latex_name = 'R_{mol}'
    default = 8.314472

class P_g(Variable):
    """Pressure of gas."""
    unit = pascal

class V_g(Variable):
    """Volume of gas."""
    unit = meter ** 3

class T_g(Variable):
    """Temperature of gas."""
    unit = kelvin

class eq_ideal_gas_law(Equation):
    """Ideal gas law."""    
    expr = Eq(P_g*V_g, n_g*R_mol*T_g)
```
Each variable is now treated as a sympy symbol, but with additional information attached to it, such as a docstring, unit, default value etc., which can be returned by typing e.g. `R_mol.definition.unit`. The Equation is a sympy equality, also with a docstring and with a guarantee that the dimensions are consistent on both sides when substituting standard units for the variables. 



