# 31179: RootSum.diff() returns wrong derivatives: drops poly.degree() factor and ignores polynomial parameter dependence

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31179](https://github.com/sympy/sympy/issues/31179) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-18 |
| **Updated** | 2026-11-18 |

## Body

### Description

Differentiating a `RootSum` silently returns mathematically wrong derivatives in two related places in `sympy/polys/rootoftools.py`:

#### 1. `RootSum.new()` omits the `poly.degree()` factor when `func.expr` is constant in `func.variables`

https://github.com/sympy/sympy/blob/02c63e794d/sympy/polys/rootoftools.py#L1212-L1217

```python
    @classmethod
    def new(cls, poly, func, auto=True):
        """Construct new ``RootSum`` instance. """
        if not func.expr.has(*func.variables):
            return func.expr
```

Contrast this with `RootSum.__new__` (lines 1167-1169), which correctly multiplies by the polynomial degree:

```python
        if not expr.has(var):
            return deg*expr
```

Because `RootSum._eval_derivative` calls `self.new(self.poly, func, self.auto)`, whenever differentiating `self.fun.expr` eliminates the root variable `var` (e.g., `d/dy log(w*y) = 1/y`), `RootSum.new()` returns `func.expr` instead of `poly.degree() * func.expr` — off by a factor of `deg(poly)`.

#### 2. `RootSum._eval_derivative()` ignores dependence of `self.poly` on the differentiation variable

https://github.com/sympy/sympy/blob/02c63e794d/sympy/polys/rootoftools.py#L1330-L1333

```python
    def _eval_derivative(self, x):
        var, expr = self.fun.args
        func = Lambda(var, expr.diff(x))
        return self.new(self.poly, func, self.auto)
```

For $S(x) = \sum_{P(r, x) = 0} f(r, x)$, implicit differentiation of $P(r(x), x) = 0$ gives $r'(x) = -\frac{\partial P / \partial x}{\partial P / \partial r}\big|_{r}$, so the total derivative (away from repeated roots) is:

$$\frac{d}{dx} \sum_{P(r, x) = 0} f(r, x) = \sum_{P(r, x) = 0} \left( \frac{\partial f}{\partial x}(r, x) - \frac{\partial f}{\partial r}(r, x) \frac{(\partial P / \partial x)(r, x)}{(\partial P / \partial r)(r, x)} \right)$$

`_eval_derivative` completely omits the second term. When `self.poly` depends on `x`:
- If `self.fun.expr` does not explicitly contain `x`, `S.diff(x)` silently returns `0`.
- Even for `RootSum` expressions produced directly by `integrate()` on parametric rational functions (such as `integrate(1 / (x**3 - a), x)`), differentiating with respect to the parameter `a` silently produces a wrong expression that violates Leibniz's rule (`d/dx(F.diff(a)) != f.diff(a)`).

### Reproducible Examples

```python
from sympy import symbols, RootSum, Lambda, Poly, log, exp, integrate, simplify

x, y, a = symbols('x y a')

# --- Bug 1: RootSum.new() drops poly.degree() factor ---
P = Poly(x**3 + x + 1, x)
print(RootSum(P, Lambda(x, 1)))          # 3
print(RootSum.new(P, Lambda(x, 1)))      # 1  (expected 3)

S1 = RootSum(x**3 + x + 1, Lambda(x, log(x * y)))
print(S1.diff(y))                        # 1/y  (WRONG)
print(S1.doit().diff(y).simplify())      # 3/y  (expected)

# --- Bug 2a: RootSum._eval_derivative() ignores poly dependence on a ---
S2 = RootSum(x**2 - a, Lambda(x, exp(x)), x)
print(S2.diff(a))                        # 0  (WRONG)
print(S2.doit().diff(a))                 # exp(sqrt(a))/(2*sqrt(a)) - exp(-sqrt(a))/(2*sqrt(a))
# At a = 1: actual = 0, true value = sinh(1) ~= 1.1752011936

# --- Bug 2b: Real-world impact on integrate(...).diff(parameter) ---
f = 1 / (x**3 - a)
F = integrate(f, x)
print(F)                                 # RootSum(27*a**2*w**3 - 1, Lambda(w, w*log(x - 3*a*w)))
print(simplify(F.diff(a).diff(x)))       # (a + 2*x**3)/(a*(a - x**3)**2)  (WRONG)
print(simplify(f.diff(a)))               # (a - x**3)**(-2)                (expected)

# Numerical check at x = 2, a = 1:
eps = 1e-6
num_da = (F.subs({x: 2, a: 1 + eps}).evalf() - F.subs({x: 2, a: 1 - eps}).evalf()) / (2 * eps)
print("Finite diff dF/da:", complex(num_da))                        # (-0.007379740277+0j)
print("SymPy F.diff(a):  ", complex(F.diff(a).subs({x: 2, a: 1})))  # (-0.285714285714+0j)
```

### Expected Behavior

1. `RootSum.new(poly, func, auto=True)` should return `poly.degree() * func.expr` when `not func.expr.has(*func.variables)` (matching `RootSum.__new__`), so `S1.diff(y)` evaluates to `3/y`.
2. `RootSum._eval_derivative(x)` should account for `self.poly`'s dependence on `x` (either via the implicit-differentiation formula when `self.poly` is square-free in its generator, or by returning an unevaluated `Derivative` when it cannot be differentiated safely, rather than silently dropping the `dP/dx` term).

### Environment

- SymPy: `master` (`02c63e794d`)
- Python: `3.11.9`

