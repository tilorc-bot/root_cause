# 18136: fourier_transform possibly wrong result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18136](https://github.com/sympy/sympy/issues/18136) |
| **State** | open |
| **Labels** | `integrals.transforms` |
| **Opened** | 2019-12-26 |
| **Updated** | 2020-01-02 |

## Body

I'm trying to use Sympy for some school work and solving PDEs. I need to make the Fourier transform of function 1/(x^2+1). Sympy returns pi\*exp(-2\*pi\*xi). This result however doesn't inverse transform to original function. Mathematica and Matlab transform it correctly to pi\*exp(-2\*pi\*Abs(xi)). Is this a bug or am I doing something wrong? Here is the code which doesn't work for me:

```
import sympy as sp

x,xi = sp.symbols('x, xi', real=True)

f = 1/(1+x**2)
ft = sp.fourier_transform(f,x,xi)
fb = sp.inverse_fourier_transform(ft,xi,x)
display(fb)
```

When I set the ft manually as result from Mathematica, it's OK.

```
ft = sp.pi*sp.exp(-2*sp.pi*sp.Abs(xi))
fb = sp.inverse_fourier_transform(ft,xi,x)
display(fb)
```
