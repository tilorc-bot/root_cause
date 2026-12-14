# 27568: Simple piecewise integral result does not simplify nicely

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27568](https://github.com/sympy/sympy/issues/27568) |
| **State** | open |
| **Labels** | `assumptions`, `integrals.meijerg` |
| **Opened** | 2025-02-08 |
| **Updated** | 2025-03-01 |

## Body

The following example comes from [a paper about Maple's assumption system][1]. Consider:

$$\int_{0}^{\infty} x e^{-ax} dx = 
\begin{cases}
  \frac{1}{a^2}, & \text{if } a > 0, \\
  \infty, & \text{otherwise}
\end{cases}$$

If we know $a = b^2$ where $b$ is a real number, we can infer $a > 0$ and simplify the piecewise formula to $\frac{1}{a^2}$ . However, SymPy is currently not able to make this simplification:

```python
>>> from sympy import symbols, integrate, oo, exp, pprint
>>> x, b = symbols('x b', real=True)
>>> a = b**2
>>> integral = integrate(x * exp(-a * x), (x, 0, oo))
>>> pprint(integral)
⎧     1                        π
⎪     ──        for │arg(b)│ < ─
⎪      4                       4
⎪     b                         
⎪                               
⎪∞                              
⎨⌠                              
⎪⎮      2                       
⎪⎮    -b ⋅x                     
⎪⎮ x⋅ℯ      dx     otherwise    
⎪⌡                              
⎪0                              
⎩         
```

If a is assumed to be positive, zero, or negative, the integral simplifies in a nice way: 
```python
>>> x = symbols('x', real=True)
>>> a = symbols('a', real=True, positive=True)
>>> integrate(x * exp(-a * x), (x, 0, oo))
a**(-2)
>>> a = symbols('a', real=True, zero=True)
>>> integrate(x * exp(-a * x), (x, 0, oo))
oo
>>> a = symbols('a', real=True, negative=True)
>>> integrate(x * exp(-a * x), (x, 0, oo))
oo
```
However, if a is assumed to be nonpositive, this doesn't work:
```python
>>> a = symbols('a', real=True, nonpositive=True)
>>> pprint(integrate(x * exp(-a * x), (x, 0, oo)))
⎧     1                       π
⎪     ──       for │arg(a)│ < ─
⎪      2                      2
⎪     a                        
⎪                              
⎨∞                             
⎪⌠                             
⎪⎮    -a⋅x                     
⎪⎮ x⋅ℯ     dx     otherwise    
⎪⌡                             
⎩0     
```

**References**

1) Weibel, T., Gonnet, G.H. (1993). An assume facility for CAS, with a sample implementation for Maple. In: Fitch, J. (eds) Design and Implementation of Symbolic Computation Systems. DISCO 1992. Lecture Notes in Computer Science, vol 721. Springer, Berlin, Heidelberg. https://doi.org/10.1007/3-540-57272-4_27



[1]: https://link.springer.com/chapter/10.1007/3-540-57272-4_27
