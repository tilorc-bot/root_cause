# 29904: Notes on `dsolve`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29904](https://github.com/sympy/sympy/issues/29904) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2026-06-17 |
| **Updated** | 2026-06-20 |

## Body

## About `SingleODESolver`
Each solver inherits from `SingleODESolver` and implements methods such as `_matches` and `_get_general_solution`. Of these, `_matches` returns `True` if the given differential equation can be solved by that solver. However, the strictness of this criterion is ambiguous. `classify_ode` calls `_matches` and returns hints that may be able to solve the ODE, but since it is expected to perform this check quickly, it would not be surprising for false positives to be included.

For example, `Factorable` returns `True` from `_matches` when factorization is possible, but this of course does not guarantee that each factor can be solved. On the other hand, `NthAlgebraic` goes as far as solving the equation inside `_matches` before returning a Boolean value.

Also, when `dsolve` is called with `hint='default'`, if no solution is found using the first hint it tries, the entire solving process is regarded as having failed, even though the equation might be solvable with another hint. This seems to be based on the assumption that `_matches` strictly determines solvability.

* We need to clarify what it means for `_matches` to return `True`. I think it would be better for `True` to mean only that the solver may be able to solve the equation.
* In that case, when `hint='default'` is used, if no solution is found with one hint, `dsolve` should try the next hint. If all candidate hints fail, it should then report that no solution was found.
* `NthAlgebraic._matches` should not go as far as actually solving the equation.


## Document Obsolescence
`checkodesol` has been moved to `subscheck.py`.

https://github.com/sympy/sympy/blob/574175d9b453fce7ee13ac4aced72fc80eacc4fb/sympy/solvers/ode/ode.py#L20-L21

## 2nd_linear_normal_form
Since $f'' + P(x) f' + Q(x) f = 0$ can be transformed into $u'' + R(x) u = 0$, it suffices to solve this differential equation for `u`.

The name is tentative, but one possible approach would be to add a solver like the following.
```python
class SecondLinearNormalForm(SingleODESolver):
    """
    Solve second-order homogeneous linear ODEs by reducing
        f'' + P(x) f' + Q(x) f = 0

    to the normal form
        u'' + R(x) u = 0,

    using
        f = u*exp(-Integral(P(x), x)/2),
        R = Q - P'/2 - P^2/4.
    """
    hint = '2nd_linear_normal_form'
    has_integral = True
    order = [2]

    def _matches(self) -> bool:
        eq = self.ode_problem.eq_high_order_free
        fx = self.ode_problem.func
        x = self.ode_problem.sym
        order = self.ode_problem.order
        coeffs = self.ode_problem.get_linear_coefficients(eq, fx, order)
        
        if not coeffs or coeffs[2].is_zero or coeffs[-1].is_zero is not True:
            return False
        self.p = cancel(coeffs[1] / coeffs[2])
        self.q = cancel(coeffs[0] / coeffs[2])
        if self.p.is_zero:
            return False
        self.r = simplify(self.q - self.p.diff(x)/2 - self.p**2/4)
        if self.r.is_zero:
            self.uhint = "nth_algebraic"
        elif not self.r.has(x):
            self.uhint = "nth_linear_constant_coeff_homogeneous"
        elif (poly := self.r.as_poly(x)) and poly.degree() == 1:
            self.uhint = "2nd_linear_airy"
        else:
            return False
        return True

    def _get_general_solution(self, *, simplify_flag: bool = True):
        fx = self.ode_problem.func
        x = self.ode_problem.sym
        u = Function('u')
        us = dsolve(u(x).diff((x, 2)) + self.r*u(x), u(x), hint=self.uhint)
        if not isinstance(us, list):
            us = [us]
        int_p = Integral(self.p, x)
        return [Eq(fx, ufunc.rhs*exp(-int_p/2)) for ufunc in us]
```

## Other new solvers
Clairaut’s equation is an equation of the following form:

$$
y(x) = x \frac{d}{d x} y(x) + f\left(\frac{d}{d x} y(x) \right)
$$

https://en.wikipedia.org/wiki/Clairaut%27s_equation

It should also be possible to add a solver for this equation. There are other unsupported equations as well.

```python
# `_matches`
d = Dummy('d')
dy = Derivative(y(x), x)
f = (eq - y(x) + x*y(x).diff(x)).xreplace({dy: d})
not f.has(x)
```

```python
# general solution
c = Dummy('c')
Eq(y(x), c*x + f.subs(d, c))
```

```python
# singular solution
[Eq(y(x), sol[0]) for sol in solve([Eq(x*d - y(x), f), Eq(x, f.diff(d))], [y(x), d])]
```

## Other ref
#29827

## Behavior when there is no solution in Riccati
`y' = x^2 - y^2` raises `TypeError: bad operand type for unary -: 'list'`.

This is probably because the case where Riccati has no solution is not being handled properly.

```python
x = symbols('x')
y = Function('y')
ode = Eq(y(x).diff(x), x**2 - y(x)**2)
dsolve(ode, y(x))
```

## Acknowledgements
The concrete examples of these problems were found in the [12000.org database](https://groups.google.com/g/sympy/c/QdSOM-triDM).
