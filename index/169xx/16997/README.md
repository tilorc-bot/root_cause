# 16997: Tests with identical left and right hand sides

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16997](https://github.com/sympy/sympy/issues/16997) |
| **State** | open |
| **Labels** | `Testing` |
| **Opened** | 2019-06-08 |
| **Updated** | 2019-06-19 |

## Body

There are a number of tests that basically tests that the expression is not evaluated and kept as is. For this, there is the `unchanged` function in `sympy.core.expr`:

https://github.com/sympy/sympy/blob/51630a792b1ff403151e70bdd692a0d290eb09ca/sympy/core/expr.py#L3763-L3781

Here is a list of tests where that (probably) should be used instead:

```
sympy/assumptions/tests/test_assumptions_2.py:    assert Q.positive(x) == Q.positive(x)
sympy/assumptions/tests/test_assumptions_2.py:    assert ~Q.positive(x) == ~Q.positive(x)
sympy/codegen/tests/test_ast.py:    assert none == none
sympy/codegen/tests/test_fnodes.py:    assert isign(1, x) == isign(1, x)
sympy/codegen/tests/test_fnodes.py:    assert dsign(1, x) == dsign(1, x)
sympy/codegen/tests/test_fnodes.py:    assert cmplx(1, x) == cmplx(1, x)
sympy/codegen/tests/test_fnodes.py:    assert kind(x) == kind(x)
sympy/combinatorics/tests/test_free_groups.py:    assert free_group("x, y, z")[0] == free_group("x, y, z")[0]
sympy/combinatorics/tests/test_permutations.py:    assert p.get_adjacency_distance(q) == p.get_adjacency_distance(q)
sympy/combinatorics/tests/test_permutations.py:    assert p.get_positional_distance(q) == p.get_positional_distance(q)
sympy/core/tests/test_arit.py:    assert (-1)**x == (-1)**x
sympy/core/tests/test_arit.py:    assert (-1)**n == (-1)**n
sympy/core/tests/test_arit.py:    assert A/(1 + A) == A/(1 + A)
sympy/core/tests/test_complex.py:    assert sqrt(I) == sqrt(I)
sympy/core/tests/test_complex.py:    assert abs(a) == abs(a)
sympy/core/tests/test_eval.py:    assert (cos(2) / tan(2))**2 == (cos(2) / tan(2))**2
sympy/core/tests/test_function.py:    assert Lambda((), 42) == Lambda((), 42)
sympy/core/tests/test_function.py:    assert Lambda(x, x**2) == Lambda(x, x**2)
sympy/core/tests/test_function.py:    assert Lambda((x, y), 2*x) == Lambda((x, y), 2*x)
sympy/core/tests/test_function.py:    assert f == f
sympy/core/tests/test_numbers.py:    assert sqrt(Rational(1, 5)) == sqrt(Rational(1, 5))
sympy/core/tests/test_symbol.py:    assert Symbol("x") == Symbol("x")
sympy/core/tests/test_symbol.py:    assert Dummy('d', dummy_index=2) == Dummy('d', dummy_index=2)
sympy/external/tests/test_numpy.py:    assert array([one]) == array([one])
sympy/external/tests/test_numpy.py:    assert array([x]) == array([x])
sympy/functions/combinatorial/tests/test_comb_factorials.py:    assert rf(x, y) == rf(x, y)
sympy/functions/combinatorial/tests/test_comb_factorials.py:    assert ff(x, y) == ff(x, y)
sympy/functions/combinatorial/tests/test_comb_numbers.py:    assert catalan(x) == catalan(x)
sympy/functions/combinatorial/tests/test_comb_numbers.py:    assert genocchi(m) == genocchi(m)
sympy/functions/elementary/tests/test_complexes.py:    assert re(x + y) == re(x + y)
sympy/functions/elementary/tests/test_complexes.py:    assert im(x + y) == im(x + y)
sympy/functions/elementary/tests/test_exponential.py:    assert log(pi) == log(pi)
sympy/functions/elementary/tests/test_exponential.py:    assert log(17) == log(17)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert sinh(1) == sinh(1)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert sinh(x) == sinh(x)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert sinh(pi) == sinh(pi)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert sinh(2**1024 * E) == sinh(2**1024 * E)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert sinh(2 + 3*I) == sinh(2 + 3*I)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert cosh(1) == cosh(1)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert cosh(x) == cosh(x)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert cosh(2**1024 * E) == cosh(2**1024 * E)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert cosh(2 + 3*I) == cosh(2 + 3*I)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert cosh(k*pi) == cosh(k*pi)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert tanh(1) == tanh(1)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert tanh(x) == tanh(x)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert tanh(pi) == tanh(pi)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert tanh(2**1024 * E) == tanh(2**1024 * E)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert tanh(pi*I/2) == tanh(pi*I/2)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert tanh(5*pi*I/2) == tanh(5*pi*I/2)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert tanh(7*pi*I/2) == tanh(7*pi*I/2)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert tanh(2 + 3*I) == tanh(2 + 3*I)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert coth(0) == coth(0)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert coth(1) == coth(1)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert coth(x) == coth(x)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert coth(2**1024 * E) == coth(2**1024 * E)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert coth(2 + 3*I) == coth(2 + 3*I)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert asinh(x) == asinh(x)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert acosh(-x) == acosh(-x)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert asech(-x) == asech(-x)
sympy/functions/elementary/tests/test_hyperbolic.py:    assert acsch(-x) == acsch(-x)
sympy/functions/elementary/tests/test_integers.py:    assert floor(E + pi) == floor(E + pi)
sympy/functions/elementary/tests/test_integers.py:    assert floor(I + pi) == floor(I + pi)
sympy/functions/elementary/tests/test_integers.py:    assert floor(floor(x)) == floor(floor(x))
sympy/functions/elementary/tests/test_integers.py:    assert floor(x) == floor(x)
sympy/functions/elementary/tests/test_integers.py:    assert floor(2*x) == floor(2*x)
sympy/functions/elementary/tests/test_integers.py:    assert floor(k*x) == floor(k*x)
sympy/functions/elementary/tests/test_integers.py:    assert floor(k/2) == floor(k/2)
sympy/functions/elementary/tests/test_integers.py:    assert floor(x + y) == floor(x + y)
sympy/functions/elementary/tests/test_integers.py:    assert floor(x + 3) == floor(x + 3)
sympy/functions/elementary/tests/test_integers.py:    assert floor(x + k) == floor(x + k)
sympy/functions/elementary/tests/test_integers.py:    assert floor(x*I) == floor(x*I)
sympy/functions/elementary/tests/test_integers.py:    assert ceiling(E + pi) == ceiling(E + pi)
sympy/functions/elementary/tests/test_integers.py:    assert ceiling(I + pi) == ceiling(I + pi)
sympy/functions/elementary/tests/test_integers.py:    assert ceiling(ceiling(x)) == ceiling(ceiling(x))
sympy/functions/elementary/tests/test_integers.py:    assert ceiling(x) == ceiling(x)
sympy/functions/elementary/tests/test_integers.py:    assert ceiling(2*x) == ceiling(2*x)
sympy/functions/elementary/tests/test_integers.py:    assert ceiling(k*x) == ceiling(k*x)
sympy/functions/elementary/tests/test_integers.py:    assert ceiling(k/2) == ceiling(k/2)
sympy/functions/elementary/tests/test_integers.py:    assert ceiling(x + y) == ceiling(x + y)
sympy/functions/elementary/tests/test_integers.py:    assert ceiling(x + 3) == ceiling(x + 3)
sympy/functions/elementary/tests/test_integers.py:    assert ceiling(x + k) == ceiling(x + k)
sympy/functions/elementary/tests/test_integers.py:    assert ceiling(x*I) == ceiling(x*I)
sympy/functions/elementary/tests/test_integers.py:    assert frac(x + I*x) == frac(x + I*x)
sympy/functions/elementary/tests/test_miscellaneous.py:    assert Min(n, np) == Min(n, np)
sympy/functions/elementary/tests/test_miscellaneous.py:    assert Min(np, n) == Min(np, n)
sympy/functions/elementary/tests/test_miscellaneous.py:    assert Min(nn, p) == Min(nn, p)
sympy/functions/elementary/tests/test_miscellaneous.py:    assert Min(p, nn) == Min(p, nn)
sympy/functions/elementary/tests/test_miscellaneous.py:    assert Min(cos(x), sin(x)) == Min(cos(x), sin(x))
sympy/functions/elementary/tests/test_piecewise.py:    assert Piecewise((x, x < 1), (0, True)) == Piecewise((x, x < 1), (0, True))
sympy/functions/special/tests/test_error_functions.py:    assert conjugate(li(-zp)) == conjugate(li(-zp))
sympy/functions/special/tests/test_error_functions.py:    assert conjugate(li(zn)) == conjugate(li(zn))
sympy/functions/special/tests/test_error_functions.py:    assert fresnels(z) == fresnels(z)
sympy/functions/special/tests/test_error_functions.py:    assert fresnelc(z) == fresnelc(z)
sympy/functions/special/tests/test_gamma_functions.py:    assert conjugate(lowergamma(x, 0)) == conjugate(lowergamma(x, 0))
sympy/functions/special/tests/test_gamma_functions.py:    assert conjugate(lowergamma(x, -oo)) == conjugate(lowergamma(x, -oo))
sympy/functions/special/tests/test_gamma_functions.py:    assert conjugate(uppergamma(x, -oo)) == conjugate(uppergamma(x, -oo))
sympy/functions/special/tests/test_gamma_functions.py:    assert conjugate(loggamma(0)) == conjugate(loggamma(0))
sympy/functions/special/tests/test_gamma_functions.py:    assert conjugate(loggamma(-oo)) == conjugate(loggamma(-oo))
sympy/functions/special/tests/test_singularity_functions.py:    assert SingularityFunction(x, 5, n) == SingularityFunction(x, 5, n)
sympy/functions/special/tests/test_spec_polynomials.py:    assert hermite(n, x) == hermite(n, x)
sympy/functions/special/tests/test_spec_polynomials.py:    assert hermite(-n, x) == hermite(-n, x)
sympy/geometry/tests/test_line.py:    assert Line(p1, p2) == Line(p1, p2)
sympy/integrals/rubi/tests/test_utility_function.py:    assert Util_Coefficient(a + b*x + c*x**3, x, a) == Util_Coefficient(a + b*x + c*x**3, x, a)
sympy/integrals/rubi/tests/test_utility_function.py:    assert AppellF1(a, b, c, d, e, f) == AppellF1(a, b, c, d, e, f)
sympy/integrals/rubi/tests/test_utility_function.py:    assert Discriminant(1/x, x) == Discriminant(1/x, x)
sympy/integrals/tests/test_integrals.py:    assert Integral(in_3, x) == Integral(in_3, x)
sympy/matrices/expressions/tests/test_matexpr.py:    assert z == z
sympy/matrices/expressions/tests/test_matexpr.py:    assert I == I
sympy/physics/quantum/tests/test_boson.py:    assert BosonOp("a") == BosonOp("a")
sympy/physics/quantum/tests/test_fermion.py:    assert FermionOp("c") == FermionOp("c")
sympy/physics/tests/test_paulialgebra.py:    assert sigma1 == sigma1
sympy/physics/tests/test_physics_matrices.py:    assert sigma1 == sigma1
sympy/physics/units/tests/test_quantities.py:    assert 10*m == 10*m
sympy/polys/agca/tests/test_homomorphisms.py:    assert f == f
sympy/polys/agca/tests/test_ideals.py:    assert I == I
sympy/polys/tests/test_densetools.py:    assert dup_diff(f, 1, ZZ) == dup_diff(f, 1, ZZ)
sympy/polys/tests/test_densetools.py:    assert dup_diff(f, 1, K) == dup_diff(f, 1, K)
sympy/polys/tests/test_densetools.py:    assert dmp_diff(f_6, 1, 3, ZZ) == dmp_diff(f_6, 1, 3, ZZ)
sympy/polys/tests/test_densetools.py:    assert dmp_diff(F_6, 1, 3, K) == dmp_diff(F_6, 1, 3, K)
sympy/polys/tests/test_fields.py:    assert field("x,y,z", QQ)[0] == field("x,y,z", QQ)[0]
sympy/polys/tests/test_orderings.py:    assert lex((1, 2, 3)) == lex((1, 2, 3))
sympy/polys/tests/test_orderings.py:    assert grlex((1, 2, 3)) == grlex((1, 2, 3))
sympy/polys/tests/test_orderings.py:    assert grevlex((1, 2, 3)) == grevlex((1, 2, 3))
sympy/polys/tests/test_rings.py:    assert ring("x,y,z", QQ)[0] == ring("x,y,z", QQ)[0]
sympy/polys/tests/test_rings.py:    assert x**(-1) == x**(-1)
sympy/series/tests/test_order.py:    assert Order(x) + exp(1/x) == Order(x) + exp(1/x)
sympy/series/tests/test_order.py:    assert 1/x + O(1) == 1/x + O(1)
sympy/simplify/tests/test_function.py:    assert Hyper_Function([1], []) == Hyper_Function([1], [])
sympy/simplify/tests/test_powsimp.py:    assert exp(x)*exp(y) == exp(x)*exp(y)
sympy/simplify/tests/test_powsimp.py:    assert exp_polar(x)*exp_polar(y) == exp_polar(x)*exp_polar(y)
sympy/stats/tests/test_symbolic_probability.py:    assert Variance(X**2) == Variance(X**2)
```

The list can be generated by 

`git grep -E "assert (.*) == \1$"`

{@smichr: suggest reading #2942 before making changes}

Also #5136
