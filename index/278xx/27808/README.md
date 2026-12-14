# 27808: ENH: formula for integrating arbitrary negative powers of two offset, purely quadratic polynomials

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27808](https://github.com/sympy/sympy/issues/27808) |
| **State** | open |
| **Labels** | `Performance`, `integrals`, `polys` |
| **Opened** | 2025-03-22 |
| **Updated** | 2025-03-24 |

## Body

Hi 👋 

A long time ago I proved[^1] a formula for solving the following integrals

$$I_{m,n}(a,b,c,d):=\int_{-\infty}^{\infty} \frac{1}{(a^2(x-b)^2 + c^2)^m} \frac{1}{(x^2+d^2)^n} \mathrm{d}x$$

where 

$$m,n\in\mathbb{N}, \hspace{1em} a\in\mathbb{R}^+_0, \hspace{1em} b\in\mathbb{R}, \hspace{1em} c,d\in\mathbb{R}^+$$

Although I'm obviously biased, these are pretty useful, because - with a trivial transformation - this means one can solve

$$\int_{-\infty}^{\infty} \frac{1}{(r(x-s)^2 + t)^m} \frac{1}{(u(x-v)^2+w)^n} \mathrm{d}x$$

as long as the signs match between $r$ and $t$, resp. $u$ and $w$ (otherwise the integrand would have a singularity). This happens to be a very general form that's amenable to extracting sharp estimates for the convolution of two decaying functions. The purely quadratic functions in the denominator are not unlike (a regularized) $\frac{1}{|x|^2}$, shifted appropriately in position and amplitude, so one can usually find a good envelope for each of the functions being convolved that maximises the power `m` resp. `n` (the higher the power, the better the estimate), for pretty general functions.

I have several formulæ for the exact computation of this, but although I'm not familiar with the internals of sympy, the more interesting aspect might be that $I_{m,n}$ has an explicit generating function. In other words, the result is just a handful of derivatives away, which I understand sympy to be very good at:

$$ I_{m,n} = [y^{m-1} z^{n-1}] \frac{\pi}{\sqrt{c^2-y}\sqrt{d^2-z}}\frac{\sqrt{c^2-y}+a\sqrt{d^2-z}}{(\sqrt{c^2-y}+a\sqrt{d^2-z})^2+a^2b^2}
= \mathrm{Re} [y^{m-1} z^{n-1}] \frac{\pi}{\sqrt{c^2-y}\sqrt{d^2-z}}\frac{1}{\sqrt{c^2-y}+a\sqrt{d^2-z} +\mathrm{i}ab} $$

(to take notation from [generatingfunctionology](https://www2.math.upenn.edu/~wilf/gfology2.pdf), $[x^n] f(x):=\frac{1}{n!}\frac{\mathrm{d}^nf(x)}{\mathrm{d}x^n}\huge|_{x=0}$, which corresponds to the n-th coefficient of the power series for f)

There's also a closed-form calculation that can be calculated explicitly (though I suspect this is slower computationally):

$$ I_{m,n} = \frac{\pi}\{((c+ad)^2 + a^2b^2))^{m+n-1}} \frac{1}{c^{2m-1}}\frac{1}{d^{2n-1}} \sum_{i+j+2k=2m+2n-3; i\ge2m-1 \lor j\ge2n-1}
K^{m,n}_{i,j}c^i(ad)^j(ab)^{2k}$$

Here the constants $K^{m,n}_{i,j}$ have various formulæ in terms of sums of binomial coefficients, as well as their own generating function (which is essentially a more granular variant of the one above, i.e. with yet more variables to differentiate).

I raise this issue, because I tried the integral with current sympy, and even with low values for m & n, the computation does not seem to finish (or gets killed outright).

```python
>>> from sympy import *
>>> __version__
'1.13.3'
>>> x = symbols('x', real=True)
>>> a = symbols('a', real=True, negative=False)
>>> b = symbols('b', real=True)
>>> c, d = symbols('c d', real=True, positive=True)
>>> m, n = symbols('m n', integer=True, positive=True)
>>> f = (a**2*(x-b)**2 + c**2)**(-m)*(x**2+d**2)**(-n)
>>> m_val, n_val = 1, 1
>>> integrate(f.subs({m: m_val, n: n_val}), x)
# not finished after ~20min
>>> m_val, n_val = 2, 2
>>> integrate(f.subs({m: m_val, n: n_val}), x)
[1]+  Killed                  python
Killed
```
Compare that to
```python
>>> y, z = symbols('y z', real=True)
>>> # use variant with less factors to differentiate --> faster
>>> gen_func = pi / (sqrt(c**2 - y) * sqrt(d**2 - z)) * 1 / (sqrt(c**2 - y) + a * sqrt(d**2 - z) + I*a*b)
>>> # random selection of actual values to be able to compare to numerical results
>>> a_val, b_val, c_val, d_val = E, -3, S.EulerGamma, S.GoldenRatio
>>>
>>> m_val, n_val = 1, 1
>>> re(diff(gen_func, y, m_val-1, z, n_val-1).subs({y: 0, z: 0}) / factorial(m_val-1) / factorial(n_val-1))  # instantaneous
pi*(a*d + c)/(c*d*(a**2*b**2 + (a*d + c)**2))
>>> _.subs({a: a_val, b: b_val, c: c_val, d: d_val}).evalf()
0.183397617414567
>>> Integral(f.subs({a: a_val, b: b_val, c: c_val, d: d_val, m: m_val, n: n_val}), (x, -oo, oo)).evalf()
0.183397617414567
>>> 
>>> m_val, n_val = 2, 2
>>> re(diff(gen_func, y, m_val-1, z, n_val-1).subs({y: 0, z: 0}) / factorial(m_val-1) / factorial(n_val-1))  # instantaneous
pi*a*b*(-4*a**2*b*(a*d + c)/(c**2*d**2*(a**2*b**2 + (a*d + c)**2)**2) - a**2*b/(c**3*d**2*(a**2*b**2 + (a*d + c)**2)) - a*b/(c**2*d**3*(a**2*b**2 + (a*d + c)**2)))/(4*(a**2*b**2 + (a*d + c)**2)) + pi*(a*d + c)*(2*a*(-a**2*b**2/(a**2*b**2 + (a*d + c)**2)**2 + (a*d + c)**2/(a**2*b**2 + (a*d + c)**2)**2)/(c**2*d**2) + a*(a*d + c)/(c**3*d**2*(a**2*b**2 + (a*d + c)**2)) + (a*d + c)/(c**2*d**3*(a**2*b**2 + (a*d + c)**2)) + 1/(c**3*d**3))/(4*(a**2*b**2 + (a*d + c)**2))
>>> _.subs({a: a_val, b: b_val, c: c_val, d: d_val}).evalf()
0.0229175465630382
>>> Integral(f.subs({a: a_val, b: b_val, c: c_val, d: d_val, m: m_val, n: n_val}), (x, -oo, oo)).evalf()
0.0229175465630382
>>>
>>> m_val, n_val = 3, 5
>>> re(diff(gen_func, y, m_val-1, z, n_val-1).subs({y: 0, z: 0}) / factorial(m_val-1) / factorial(n_val-1))  # <1 sec
[omitted]
>>> _.subs({a: a_val, b: b_val, c: c_val, d: d_val}).evalf()
3.39105310014472e-5
>>> Integral(f.subs({a: a_val, b: b_val, c: c_val, d: d_val, m: m_val, n: n_val}), (x, -oo, oo)).evalf()
3.39105310014472e-5
>>>
>>> m_val, n_val = 5, 8
>>> re(diff(gen_func, y, m_val-1, z, n_val-1).subs({y: 0, z: 0}) / factorial(m_val-1) / factorial(n_val-1))  # ~12 sec
[omitted]
>>> _.subs({a: a_val, b: b_val, c: c_val, d: d_val}).evalf()
1.41918097823005e-7
>>> Integral(f.subs({a: a_val, b: b_val, c: c_val, d: d_val, m: m_val, n: n_val}), (x, -oo, oo)).evalf()
1.41918097823005e-7
```

PS. As a mathematical sidenote not directly related to symbolic integration, the condition $i\ge2m-1 \lor j\ge2n-1$ in the summation formulation has a hidden super-power, because it allows iterative application of a derived estimate (e.g. if one has to deal with a convolution in $\mathbb{R}^n$):

$$ I_{m,n} \le C \Bigl( \frac{a^{2n-1}}{(a^2b^2 + a^2d^2 + c^2)^n} \frac{1}{c^{2m-1}} +  \frac{1}{(a^2b^2 + a^2d^2 + c^2)^m} \frac{1}{d^{2n-1}} \Bigr) $$ 

where the constant $C$ is independent of $a,b,c,d$ **and** all of those quantities are present in the same denominator (which means translates from dimensions not currently being integrated over all survive). It's quite surprising, because it essentially boils down to estimating the convolution of two decaying functions $f$ and $g$ to[^2]

$$ f(x) g(x)\huge|_{x=\mathrm{max}_y f(y)} + $$ 

$$ f(x) g(x)\huge|_{x=\mathrm{max}_y g(y)} $$

(modulo an unavoidable reduction in the power of the denominator by virtue of integration).

[^1]: in my PhD [thesis](https://www.research-collection.ethz.ch/handle/20.500.11850/109972) (appendix A), resp. this [paper](https://doi.org/10.1016/j.jat.2018.05.003)

[^2]: extra line because github's latex rendering breaks otherwise

