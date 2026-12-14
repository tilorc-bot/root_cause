# 26776: Odd order derivatives of `DiracDelta` breaks commutativity of convolution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26776](https://github.com/sympy/sympy/issues/26776) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2024-07-06 |
| **Updated** | 2024-07-06 |

## Body

Sympy version: 1.12.1
To reproduce this issue:
(convolve(f,g,t,tau) implements the convolution integral $\int_{-\infty}^{\infty}f(\tau)g(t-\tau)d\tau$ for $f(t)$ and $g(t)$ )
```
import sympy as sy
t,tau = sy.symbols('t,tau')
F = t**3/6
G1 = sy.DiracDelta(t,1)
G3 = sy.DiracDelta(t,3)
def convolve(f,g,t,tau):
  f = sy.S(f).subs(t,tau)
  g = sy.S(g).subs(t,t-tau)
  return (f*g).integrate((tau,-sy.oo,sy.oo)).simplify()
print('F*G1:', convolve(F,G1,t,tau), 'G1*F:', convolve(G1,F,t,tau))
print('F*G3:', convolve(F,G3,t,tau), 'G3*F:', convolve(G3,F,t,tau))
```
Returns result that breaks commutativity of convolution:
```
F*G1: -t**2/2 G1*F: t**2/2
F*G3: -1 G3*F: 1
```
Expected result:
```
F*G1: t**2/2 G1*F: t**2/2
F*G3: 1 G3*F: 1
```
