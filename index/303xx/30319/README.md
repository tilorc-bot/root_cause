# 30319: Some wrong result answers from integrate()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30319](https://github.com/sympy/sympy/issues/30319) |
| **State** | open |
| **Labels** | `Wrong Result`, `integrals`, `integrals.meijerg` |
| **Opened** | 2026-08-21 |
| **Updated** | 2026-09-05 |

## Body

These were found by Claude running against the [MIT Bee](https://math.mit.edu/~yyao1/integrationbee.html) integration problems, which are collected in the [integration-test-suites](https://github.com/asmeurer/integration-test-suites/blob/main/data/mit_bee_official/PROVENANCE.md) repo (see #30317).

**1. `Abs(sin(n*x))` over `[0, n*pi]`: returns one period instead of the whole range**

$$\int_0^{n\pi} \lvert\sin nx\rvert dx = 2n$$

```python
>>> integrate(Abs(sin(2*x)), (x, 0, 2*pi))   # should be 4
2
>>> integrate(Abs(sin(3*x)), (x, 0, 3*pi))   # should be 6
2/3
```

**2. `meijerint_definite` adds a spurious $-2\pi$ (plain `integrate` gets this right)**

$$\int_0^{\pi/2} \frac{\sin 4x}{\sin x} dx = \frac{4}{3}$$

```python
>>> meijerint_definite(sin(4*x)/sin(x), x, 0, pi/2)
(4/3 - 2*pi, True)
```

**3. Wrong zero for a non-odd integrand**

$$\int_{-\infty}^{\infty} \frac{(x^3-4x)\sin x + (3x^2-4)\cos x}{(x^3-4x)^2 + \cos^2 x} dx = -3\pi$$

```python
>>> integrate(((x**3 - 4*x)*sin(x) + (3*x**2 - 4)*cos(x))/((x**3 - 4*x)**2 + cos(x)**2), (x, -oo, oo))
0
```

**4. Misses the antiderivative's jump at $x = 1/\sqrt{3}$ (where $1 - 3x^2 = 0$)**

$$\int_0^{\sqrt{3}} \arctan\frac{3x - x^3}{1 - 3x^2} dx = \frac{\pi}{\sqrt{3}} - 3\log 2$$

```python
>>> integrate(atan((3*x - x**3)/(1 - 3*x**2)), (x, 0, sqrt(3)))   # = -3*log(2); the pi/sqrt(3) is missing
-3*log(4)/2
```

**5. Antiderivatives wrong on the negative real axis, where the integrand is real**

Each result's derivative differs from the integrand at e.g. $x = -333/64$ (numerically confirmed).

$$\int \frac{dx}{x\sqrt{x^2-2}} = -\frac{1}{\sqrt{2}}\arctan\frac{\sqrt{2}}{\sqrt{x^2-2}} + C \quad\text{(valid on both components of } \lvert x\rvert > \sqrt{2}\text{)}$$

```python
>>> integrate(1/(x*sqrt(x**2 - 2)), x)   # the asin branch differentiates to 1/(|x|*sqrt(x**2-2))
Piecewise((sqrt(2)*I*acosh(sqrt(2)/x)/2, 1/Abs(x**2) > 1/2), (-sqrt(2)*asin(sqrt(2)/x)/2, True))
```

$$\int \frac{\sqrt{x^2-1}}{x} dx = \sqrt{x^2-1} - \arctan\sqrt{x^2-1} + C \quad\text{(valid on both components of } \lvert x\rvert > 1\text{)}$$

```python
>>> integrate(sqrt(x**2 - 1)/x, x)   # wrong for x < -1
Piecewise((-I*x/sqrt(-1 + x**(-2)) - I*acosh(1/x) + I/(x*sqrt(-1 + x**(-2))), 1/Abs(x**2) > 1), (x/sqrt(1 - 1/x**2) + asin(1/x) - 1/(x*sqrt(1 - 1/x**2)), True))
```

$$\int x^2\cos(\mathrm{arccsc}(x)) dx = \frac{\mathrm{sgn}(x)(x^2-1)^{3/2}}{3} + C,\qquad \cos(\mathrm{arccsc}(x)) = \sqrt{1 - 1/x^2} \ge 0$$

```python
>>> integrate(x**2*cos(acsc(x)), x)   # the |x| > 1 branch is only right for x > 1
Piecewise((x**2*sqrt(x**2 - 1)/3 - sqrt(x**2 - 1)/3, Abs(x**2) > 1), (I*x**2*sqrt(1 - x**2)/3 - I*sqrt(1 - x**2)/3, True))
```

**6. Piecewise result with an unsatisfiable first branch**

$$\int x^{1/4}\log x\ dx = \frac{4}{5}x^{5/4}\log x - \frac{16}{25}x^{5/4} + C$$

```python
>>> integrate(x**Rational(1, 4)*log(x), x)   # (Abs(x) < 1) & (1/Abs(x) < 1) is unsatisfiable
Piecewise((0, (Abs(x) < 1) & (1/Abs(x) < 1)), (4*x**(5/4)*log(x)/5 - 16*x**(5/4)/25, Abs(x) < 1), (-4*x**(5/4)*log(1/x)/5 - 16*x**(5/4)/25, 1/Abs(x) < 1), (-x**(5/4)*meijerg(((-1/4,), (1, 1)), ((0, 0), (-5/4,)), x) + x**(5/4)*meijerg(((-1/4, 1, 1), ()), ((), (-5/4, 0, 0)), x), True))
```

