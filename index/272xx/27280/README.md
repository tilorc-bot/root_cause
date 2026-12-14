# 27280: Sympy gives a wrong result for an integral containing complex constants

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27280](https://github.com/sympy/sympy/issues/27280) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2024-11-19 |
| **Updated** | 2024-12-13 |

## Body

I asked SymPy to evaluate the following integral:

$$
\int\limits_{0}^{1} \left(b-a\right) e^{t (re{\left(b\right))} + \left(1 - t\right) (re{\left(a\right))}} dt,
$$

with $re(a)$ and $re(b)$ being the real parts of two complex constants $a$ and $b$. If $re(a) = re(b)$, the integral should give $(b-a)e^{re(a)}$.

I use the following code to calculate the integral:

```
# SymPy Version is 1.13.2

import sympy as sp

a, b, z = sp.symbols('a, b, z')
t = sp.symbols('t', real=True)

f = (b - a) * sp.exp(t * sp.re(b) + (1 - t) * sp.re(a))

sp.integrate(f, (t, 0, 1))
```

and the result is

$$
\begin{cases} - \frac{\left(a - b\right) e^{{re}{\left(a\right)}}}{{re}{\left(a\right)} - {re}{\left(b\right)}} + \frac{\left(a - b\right) e^{{re}{\left(b\right)}}}{{re}{\left(a\right)} - {re}{\left(b\right)}} & \text{for} & {re}{\left(a\right)} - {re}{\left(b\right)} \neq 0 \\ & \text{and} & (b-a) & \text{otherwise} \end{cases}
$$

The SymPy result for the $re(a)\neq re(b)$ case is correct but for the other case, a factor of $e^{re(a)}$ is missing.
