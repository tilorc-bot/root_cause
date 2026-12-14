# 27300: Wrong result for an integral over complex exponential with a Diracdelta function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27300](https://github.com/sympy/sympy/issues/27300) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2024-11-22 |
| **Updated** | 2024-11-22 |

## Body

I ask Sympy for the complex integral

$$
\int_0^{2\pi} \exp(-i m\phi) \delta(\phi-\phi_0) d\phi,
$$

where $m$ is an integer and $\delta$ is the Diracdelta distribution. For $\phi0=0$, the above integral yields 0 with SymPy although it should be 1 (or 1/2 depending on the definition of the Delta function if the integral starts at the argument of the $\delta$). For $0<\phi_0<2\pi$, the SymPy result seems correct. 

Interestingly, I obtain the (correct) result of 1/2 for $\phi_0 = 2\pi$ but zero again for $\phi_0 = 4\pi$.

Here is my code:

```
import sympy as sp
# The SymPy version is 1.13.2

phi = sp.symbols(r'\phi', real=True)
m = sp.symbols('m', integer=True)

# This yields 0; it should be 1/2 (phi0 = 0)
sp.integrate(sp.exp(-sp.I * m * phi) * sp.DiracDelta(phi), (phi, 0, 2 * sp.pi))

# This is correct (phi0 = pi/2)
sp.integrate(sp.exp(-sp.I * m * phi) * sp.DiracDelta(phi - sp.pi/2), (phi, 0, 2 * sp.pi))

# This is correct too (phi0 = 2pi)
sp.integrate(sp.exp(-sp.I * m * phi) * sp.DiracDelta(phi - 2 * sp.pi), (phi, 0, 2 * sp.pi))

# Wrong again (phi0 = 4pi)
sp.integrate(sp.exp(-sp.I * m * phi) * sp.DiracDelta(phi - 4 * sp.pi), (phi, 0, 2 * sp.pi))
```
