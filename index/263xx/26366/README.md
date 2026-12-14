# 26366: `parse_latex` seems not to work well on complex latex expression.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26366](https://github.com/sympy/sympy/issues/26366) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-03-18 |
| **Updated** | 2024-03-22 |

## Body

In some simple or official examples, it can return Sympy expressions correctly.

```python
from sympy.parsing.latex import parse_latex

latex_expr = r"P\times\left(\frac{J}{1-\left(1+\frac{J}{100}\right)^{-n}}\right)"
print(parse_latex(latex_expr))
# P*(J/(1 - 1/(J/100 + 1)**n))    this is correct.
```

However I have some complex latex expressions in my work scenario, such as below:

```python
from sympy.parsing.latex import parse_latex

latex_expr = r"\frac{\rho_1-\rho_2}{\rho_1 + \rho_2} {g}_{k} + \frac{\gamma k^3}{\rho_1 + \rho_2} - \frac{\rho_1 \rho_2}{(\rho_1 + \rho_2)^2} U^2 k^2"
print(parse_latex(latex_expr))
# g*((rho_{1} - rho_{2})/(rho_{1} + rho_{2}))
```

But if I put this formula into the latex online website, it will be render as:
![image](https://github.com/sympy/sympy/assets/28704977/1556f8a2-8215-4ec4-9c3e-cfb0339c2384)

And when I substitute `{g}_{k}` which is in the latex_expr variable  with this `{g}` 

```python
from sympy.parsing.latex import parse_latex

# then re-run this snippet:
latex_expr = r"\frac{\rho_1-\rho_2}{\rho_1 + \rho_2} {g} + \frac{\gamma k^3}{\rho_1 + \rho_2} - \frac{\rho_1 \rho_2}{(\rho_1 + \rho_2)^2} U^2 k^2"
print(parse_latex(latex_expr))
# -U**2*k**2*(rho_{1}*rho_{2})/((rho_{1} + rho_{2})**2) + (g*((rho_{1} - rho_{2})/(rho_{1} + rho_{2})) + (gamma*k**3)/(rho_{1} + rho_{2}))
```

Looks like it is fine. I dont understand why this is happening, as I am only replacing `{g}_{k}` with `{g}`...

And in my another latex expression:

```python
from sympy.parsing.latex import parse_latex

latex_expr = r"{P}_{PV}={P}_{N}\frac {G} {{G}_{N}}\left [ {1\, +\, \partial P\left ( {{T}_{C}-{T}_{STC}} \right )} \right ]"
print(parse_latex(latex_expr))
# P
```

This snippet code is only returning a single character `P`.  Similarly, the rendering on the LaTeX online website looks like this:
![image](https://github.com/sympy/sympy/assets/28704977/acbd1c42-c297-4cb9-acb5-13019d467474)



