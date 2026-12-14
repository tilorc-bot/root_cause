# 30837: Solution for cubic equation is wrong for singular parameters

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30837](https://github.com/sympy/sympy/issues/30837) |
| **State** | open |
| **Labels** | `Wrong Result`, `solvers.solve`, `solvers.solveset` |
| **Opened** | 2026-10-24 |
| **Updated** | 2026-11-20 |

## Body

While reviewing https://github.com/sympy/sympy/pull/30755
I discovered an outstanding bug in sympy solve/solveset for cubic equations

```python
x = symbols("x")
p, q = symbols("p q", real=True)
cubic = x**3 + p * x + q
parameters = {p: 0, q: -1}
specialized_cubic = cubic.subs(parameters)
Matrix(solve(cubic, x)).subs({p: 0, q: -1})
# Matrix([[0], [0], [0]])
Matrix(solve(cubic.subs({p: 0, q: -1}), x))
# Matrix([[1], [-1/2 - sqrt(3)*I/2], [-1/2 + sqrt(3)*I/2]])
```

For `p = 0, q = -1`, this have problem because the denominator is zero. Actually the evaluation is much more bad here that if you do `subs` with `simultaneously=True` it gets to other nonconfluent result, `nan`.

I have suggestions to use corrected formula to fix this issue.

The formulas are generated using ChatGPT, but I have verified mathematical correctness about every statements with Lean4, for example
https://github.com/sylee957/sympy-proofs/blob/b84e7981c6bfde3ac36f476bfb8b5f057560f851/SympyProofs/RealCubeRoot/Cardano/ConjugateCorrected.lean#L142-L165

# Solving by radials for real parameters

These formulas work for all real `a, b, c, d` where `a != 0`.

```python3
def cardano_modified_principal(a, b, c, d):
    a, b, c, d = map(sympify, (a, b, c, d))
    p = c / a - (b / a) ** 2 / 3
    q = 2 * (b / a) ** 3 / 27 - (b / a) * (c / a) / 3 + d / a
    delta = q**2 / 4 + p**3 / 27
    eta = (1 + sqrt(3) * I) / 2

    def T(z):
        return (
            eta * cbrt(z)
            + conjugate(eta) * conjugate(cbrt(conjugate(z)))
        )

    s = sqrt(delta)
    u = T(-q / 2 + s)
    v = T(-q / 2 - s)
    omega = (-1 + sqrt(3) * I) / 2
    shift = (b / a) / 3
    return (
        u + v - shift,
        omega * u + omega**2 * v - shift,
        omega**2 * u + omega * v - shift,
    )
```

The original idea to use modified principal cubic root comes from

https://www.curtisbright.com/quartic/modifiedprincipalroots.html

# Solving by radicals for complex parameters

These formulas work for all complex `a, b, c, d` where `a != 0`.

```python3
def cardano_conjugate_corrected(a, b, c, d):
    a, b, c, d = map(sympify, (a, b, c, d))
    p = c / a - (b / a) ** 2 / 3
    q = 2 * (b / a) ** 3 / 27 - (b / a) * (c / a) / 3 + d / a
    delta = q**2 / 4 + p**3 / 27
    A = -q / 2 + sqrt(delta)
    B = -q / 2 - sqrt(delta)
    C = -p / 3

    def E(r):
        return (
            cbrt(-1 + r * I)
            - conjugate(cbrt(-1 - r * I))
        ) / (I * sqrt(3))

    u = cbrt(A)
    w = cbrt(B)
    r = u * conjugate(u)
    e = E(r)
    v = (C * conjugate(u) + e * w) / (r + e)
    omega = (-1 + sqrt(3) * I) / 2
    shift = (b / a) / 3
    return (
        u + v - shift,
        omega * u + omega**2 * v - shift,
        omega**2 * u + omega * v - shift,
    )
```

# Solution with nonstandard cubic root

We can change the definition of cubic root to give $\sqrt[3]{-x} = -\sqrt[3]{x}$ for real numbers.

This nonstandard cubic root function can be extended analytically to complex plane, except at imaginary axis.

And it has some nice mathematical property that it commutes with complex conjugation:
that gives very very easy testing of `.is_real` because it is identical to `args[0].is_real`.

However, I believe that the only problem that such definition is not picked as standard cubic root, is that it gives discontinuity across imaginary axis.
And we end up ambiguous two choices of definitions:

```python3
Piecewise(
    (-cbrt(-z), re(z) < 0),
    (cbrt(z), True),
)

Piecewise(
    (-cbrt(-z), re(z) <= 0),
    (cbrt(z), True),
)
```

which chooses either left/right continuity in imaginary axis.

```python3
class CubicSurd(Function):
    nargs = 1

    def _eval_is_real(self):
        return self.args[0].is_real

def cardano_cubic_surd(a, b, c, d):
    a, b, c, d = map(sympify, (a, b, c, d))
    p = c / a - (b / a) ** 2 / 3
    q = 2 * (b / a) ** 3 / 27 - (b / a) * (c / a) / 3 + d / a
    delta = q**2 / 4 + p**3 / 27
    s = sqrt(delta)
    u = CubicSurd(-q / 2 + s)
    v = CubicSurd(-q / 2 - s)
    omega = (-1 + sqrt(3) * I) / 2
    shift = (b / a) / 3
    return (
        u + v - shift,
        omega * u + omega**2 * v - shift,
        omega**2 * u + omega * v - shift,
    )
```

The nice property about this is that we can define solution of cubic equation by radicals (with real `a, b, c, d`) with fewest terms as possible.
All the things like using multiplication of radicals, piecewise definition just leads to more complicated term.

Also this function can be useful addition to SymPy, because it is educationally used frequently as well.
The problem is that people learn real numbers and square roots, cube roots before understanding complex analysis:

At that background, it is hard to believe how cubic root of -1 is not defined in real numbers, even if (-1)^3 = -1 looks obvious.

The examples are Desmos graphing calculator uses `cbrt(x)` 

https://www.desmos.com/calculator

and maybe many other CAS/calculators may pick this definition implicitly as well.

# Evaluation qualiity

I note that although the all formulas above are mathematically just valid, the only differentiator is how much their evaluation is better. 

For example SymPy's solution is not rationalizing denominator and that can give extra issues with zero testing/real testing.

On the other hand, `cardano_modified_principal` gives the result that complex expansion gives trigonometric solution, which makes some "Casus irreducibilis" test easier

https://en.wikipedia.org/wiki/Casus_irreducibilis

```
cardano_modified_principal(1, 0, -3, 1)).expand(complex=True)
# Matrix([[2*cos(2*pi/9)], [-sqrt(3)*sin(2*pi/9) - cos(2*pi/9)], [-cos(2*pi/9) + sqrt(3)*sin(2*pi/9)]])
```

Also, I've proven that `cardano_cubic_surd` guarantees first solution to be real for every `a, b, c, d` so that can be useful as well
