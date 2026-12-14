# 11470: diffgeom and higher-order derivatives

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11470](https://github.com/sympy/sympy/issues/11470) |
| **State** | open |
| **Labels** | `diffgeom` |
| **Opened** | 2016-08-03 |
| **Updated** | 2019-03-13 |

## Body

I try to compute second order derivative of scalar field with `diffgeom` module.
It fails to produce the desired output and sometimes gives me the wrong answer.

```
from sympy import Symbol,Function
from sympy.diffgeom.rn import R2_r
from sympy import init_printing

init_printing()

f=Function("f")(R2_r.x,R2_r.y)
g=Function("g")(R2_r.x,R2_r.y)
p=R2_r.point([Symbol("x"), Symbol("y")])

# Let's try to compute second-order partial derivatives with diffgeom.

# Raw output after substitution.
R2_r.e_x(R2_r.e_y(g)).rcall(p)
# = Subs(Subs(Derivative(Function('g')(Dummy('xi_3'), Function('_#_0')(Dummy('Dummy_20'))), Dummy('xi_3'), Function('_#_0')(Dummy('Dummy_20'))), Tuple(Function('_#_0')(Dummy('Dummy_20'))), Tuple(Symbol('y'))), Tuple(Dummy('xi_3')), Tuple(Symbol('x')))

# doit() once
R2_r.e_x(R2_r.e_y(g)).rcall(p).doit()
# = Subs(Derivative(Function('g')(Symbol('x'), Dummy('xi_3')), Symbol('x'), Dummy('xi_3')), Tuple(Dummy('xi_3')), Tuple(Symbol('y')))

# The second call to doit() finally produces desired output.
R2_r.e_x(R2_r.e_y(g)).rcall(p).doit().doit()
# = Derivative(Function('g')(Symbol('x'), Symbol('y')), Symbol('y'), Symbol('x'))

# The things above are slightly annoying but correct.

# Now the same thing for sum f+g
R2_r.e_y(R2_r.e_x(f+g)).rcall(p)
# = Add(Subs(Subs(Derivative(Function('f')(Function('_#_1')(Dummy('Dummy_20')), Dummy('xi_3')), Function('_#_1')(Dummy('Dummy_20')), Dummy('xi_3')), Tuple(Function('_#_1')(Dummy('Dummy_20'))), Tuple(BaseScalarField(CoordSystem(Symbol('rectangular'), Patch(Symbol('origin'), Manifold(Pow(Symbol('R'), Integer(2)), Integer(2))), Tuple(Symbol('x'), Symbol('y'))), Integer(0)))), Tuple(Dummy('xi_3')), Tuple(BaseScalarField(CoordSystem(Symbol('rectangular'), Patch(Symbol('origin'), Manifold(Pow(Symbol('R'), Integer(2)), Integer(2))), Tuple(Symbol('x'), Symbol('y'))), Integer(1)))), Subs(Subs(Derivative(Function('g')(Function('_#_1')(Dummy('Dummy_20')), Dummy('xi_3')), Function('_#_1')(Dummy('Dummy_20')), Dummy('xi_3')), Tuple(Function('_#_1')(Dummy('Dummy_20'))), Tuple(BaseScalarField(CoordSystem(Symbol('rectangular'), Patch(Symbol('origin'), Manifold(Pow(Symbol('R'), Integer(2)), Integer(2))), Tuple(Symbol('x'), Symbol('y'))), Integer(0)))), Tuple(Dummy('xi_3')), Tuple(BaseScalarField(CoordSystem(Symbol('rectangular'), Patch(Symbol('origin'), Manifold(Pow(Symbol('R'), Integer(2)), Integer(2))), Tuple(Symbol('x'), Symbol('y'))), Integer(1)))))

# The same thing after doit().
R2_r.e_y(R2_r.e_x(f+g)).rcall(p).doit()
# = Add(Subs(Subs(Derivative(Function('f')(Function('_#_1')(Dummy('Dummy_20')), Dummy('xi_3')), Function('_#_1')(Dummy('Dummy_20')), Dummy('xi_3')), Tuple(Function('_#_1')(Dummy('Dummy_20'))), Tuple(BaseScalarField(CoordSystem(Symbol('rectangular'), Patch(Symbol('origin'), Manifold(Pow(Symbol('R'), Integer(2)), Integer(2))), Tuple(Symbol('x'), Symbol('y'))), Integer(0)))), Tuple(Dummy('xi_3')), Tuple(BaseScalarField(CoordSystem(Symbol('rectangular'), Patch(Symbol('origin'), Manifold(Pow(Symbol('R'), Integer(2)), Integer(2))), Tuple(Symbol('x'), Symbol('y'))), Integer(1)))), Subs(Subs(Derivative(Function('g')(Function('_#_1')(Dummy('Dummy_20')), Dummy('xi_3')), Function('_#_1')(Dummy('Dummy_20')), Dummy('xi_3')), Tuple(Function('_#_1')(Dummy('Dummy_20'))), Tuple(BaseScalarField(CoordSystem(Symbol('rectangular'), Patch(Symbol('origin'), Manifold(Pow(Symbol('R'), Integer(2)), Integer(2))), Tuple(Symbol('x'), Symbol('y'))), Integer(0)))), Tuple(Dummy('xi_3')), Tuple(BaseScalarField(CoordSystem(Symbol('rectangular'), Patch(Symbol('origin'), Manifold(Pow(Symbol('R'), Integer(2)), Integer(2))), Tuple(Symbol('x'), Symbol('y'))), Integer(1)))))

# Partial derivatives work different with the presence of sums.
# Probably, that Function('_#_1')(Dummy('Dummy_20')) should go away after doit().


# Now, the different operator: e_x(e_x(g))
# Notice a multiplier of 2 before an expression.
R2_r.e_x(R2_r.e_x(g)).rcall(p)
# = Mul(Integer(2), Subs(Derivative(Function('g')(Function('_#_1')(Dummy('Dummy_20')), Symbol('y')), Function('_#_1')(Dummy('Dummy_20')), Function('_#_1')(Dummy('Dummy_20'))), Tuple(Function('_#_1')(Dummy('Dummy_20'))), Tuple(Symbol('x'))))

# The multiplier is changed to 4 after doit().
R2_r.e_x(R2_r.e_x(g)).rcall(p).doit()
# = Mul(Integer(4), Derivative(Function('g')(Symbol('x'), Symbol('y')), Symbol('x'), Symbol('x')))

# Finally, some madness.
# Each internal doit() doubles the result.
R2_r.e_x(R2_r.e_x(g)).doit().rcall(p).doit()
R2_r.e_x(R2_r.e_x(g)).doit().doit().rcall(p).doit()
R2_r.e_x(R2_r.e_x(g)).doit().doit().doit().rcall(p).doit()

# These are just wrong.
```

