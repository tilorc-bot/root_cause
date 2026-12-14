# 13272: Sympy nonlinsolve can break and attempt to treat an expression as a symbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13272](https://github.com/sympy/sympy/issues/13272) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2017-09-08 |
| **Updated** | 2019-02-28 |

## Body

Relevant traceback with some contextual code:

```
>>> f
(-a*sin(b + c) + 5.5)**2 + (-a*sin(2*b + c) + 6.5)**2 + (-a*sin(3*b + c) + 9)**2 + (-a*sin(4*b + c) + 10)**2 + (-a*sin(5*b + c) + 12)**2 + (-a*sin(6*b + c) + 13.5)**2 + (-a*sin(7*b + c) + 15)**2 + (-a*sin(8*b + c) + 16)**2 + (-a*sin(9*b + c) + 17.5)**2 + (-a*sin(10*b + c) + 18)**2
>>> diff(f, a)/-2
(-a*sin(b + c) + 5.5)*sin(b + c) + (-a*sin(2*b + c) + 6.5)*sin(2*b + c) + (-a*sin(3*b + c) + 9)*sin(3*b + c) + (-a*sin(4*b + c) + 10)*sin(4*b + c) + (-a*sin(5*b + c) + 12)*sin(5*b + c) + (-a*sin(6*b + c) + 13.5)*sin(6*b + c) + (-a*sin(7*b + c) + 15)*sin(7*b + c) + (-a*sin(8*b + c) + 16)*sin(8*b + c) + (-a*sin(9*b + c) + 17.5)*sin(9*b + c) + (-a*sin(10*b + c) + 18)*sin(10*b + c)
>>> partial_a = diff(f, a)/-2
>>> diff(f, b)/-2
a*(-a*sin(b + c) + 5.5)*cos(b + c) + 2*a*(-a*sin(2*b + c) + 6.5)*cos(2*b + c) + 3*a*(-a*sin(3*b + c) + 9)*cos(3*b + c) + 4*a*(-a*sin(4*b + c) + 10)*cos(4*b + c) + 5*a*(-a*sin(5*b + c) + 12)*cos(5*b + c) + 6*a*(-a*sin(6*b + c) + 13.5)*cos(6*b + c) + 7*a*(-a*sin(7*b + c) + 15)*cos(7*b + c) + 8*a*(-a*sin(8*b + c) + 16)*cos(8*b + c) + 9*a*(-a*sin(9*b + c) + 17.5)*cos(9*b + c) + 10*a*(-a*sin(10*b + c) + 18)*cos(10*b + c)
>>> partial_b = diff(f, b)/-2
>>> diff(f, c)/-2
a*(-a*sin(b + c) + 5.5)*cos(b + c) + a*(-a*sin(2*b + c) + 6.5)*cos(2*b + c) + a*(-a*sin(3*b + c) + 9)*cos(3*b + c) + a*(-a*sin(4*b + c) + 10)*cos(4*b + c) + a*(-a*sin(5*b + c) + 12)*cos(5*b + c) + a*(-a*sin(6*b + c) + 13.5)*cos(6*b + c) + a*(-a*sin(7*b + c) + 15)*cos(7*b + c) + a*(-a*sin(8*b + c) + 16)*cos(8*b + c) + a*(-a*sin(9*b + c) + 17.5)*cos(9*b + c) + a*(-a*sin(10*b + c) + 18)*cos(10*b + c)
>>> partial_c = diff(f, c)/-2
>>> sympy.nonlinsolve([partial_a, partial_b, partial_c],[a,b,c])
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "C:\Python27\lib\site-packages\sympy\solvers\solveset.py", line 2160, in nonlinsolve
    polys_expr + nonpolys, symbols, exclude=denominators)
  File "C:\Python27\lib\site-packages\sympy\solvers\solveset.py", line 1818, in substitution
    old_result, solveset_real)
  File "C:\Python27\lib\site-packages\sympy\solvers\solveset.py", line 1733, in _solve_using_known_values
    soln = solver(eq2, sym)
  File "C:\Python27\lib\site-packages\sympy\solvers\solveset.py", line 925, in solveset_real
    return solveset(f, symbol, S.Reals)
  File "C:\Python27\lib\site-packages\sympy\solvers\solveset.py", line 921, in solveset
    return _solveset(f, symbol, domain, _check=True)
  File "C:\Python27\lib\site-packages\sympy\solvers\solveset.py", line 698, in _solveset
    result = _solve_trig(f, symbol, domain)
  File "C:\Python27\lib\site-packages\sympy\solvers\solveset.py", line 410, in _solve_trig
    solns = solveset_complex(g, y) - solveset_complex(h, y)
  File "C:\Python27\lib\site-packages\sympy\solvers\solveset.py", line 929, in solveset_complex
    return solveset(f, symbol, S.Complexes)
  File "C:\Python27\lib\site-packages\sympy\solvers\solveset.py", line 921, in solveset
    return _solveset(f, symbol, domain, _check=True)
  File "C:\Python27\lib\site-packages\sympy\solvers\solveset.py", line 738, in _solveset
    result += _solve_as_rational(equation, symbol, domain)
  File "C:\Python27\lib\site-packages\sympy\solvers\solveset.py", line 394, in _solve_as_rational
    return valid_solns - invalid_solns
  File "C:\Python27\lib\site-packages\sympy\sets\sets.py", line 576, in __sub__
    return Complement(self, other)
  File "C:\Python27\lib\site-packages\sympy\sets\sets.py", line 1705, in __new__
    return Complement.reduce(a, b)
  File "C:\Python27\lib\site-packages\sympy\sets\sets.py", line 1715, in reduce
    if B == S.UniversalSet or A.is_subset(B):
  File "C:\Python27\lib\site-packages\sympy\sets\sets.py", line 330, in is_subset
    return self.intersect(other) == self
  File "C:\Python27\lib\site-packages\sympy\sets\sets.py", line 108, in intersect
    return Intersection(self, other)
  File "C:\Python27\lib\site-packages\sympy\sets\sets.py", line 1501, in __new__
    return Intersection.reduce(args)
  File "C:\Python27\lib\site-packages\sympy\sets\sets.py", line 1625, in reduce
    rv = Intersection._handle_finite_sets(args)
  File "C:\Python27\lib\site-packages\sympy\sets\sets.py", line 1560, in _handle_finite_sets
    for o in fs_args + other)
  File "C:\Python27\lib\site-packages\sympy\core\logic.py", line 139, in fuzzy_and
    for ai in args:
  File "C:\Python27\lib\site-packages\sympy\sets\sets.py", line 1560, in <genexpr>
    for o in fs_args + other)
  File "C:\Python27\lib\site-packages\sympy\sets\conditionset.py", line 60, in contains
    return And(Lambda(self.sym, self.condition)(other), self.base_set.contains(other))
  File "C:\Python27\lib\site-packages\sympy\core\function.py", line 1515, in __new__
    raise TypeError('variable is not a symbol: %s' % i)
TypeError: variable is not a symbol: _y**40*a*exp(4*I*c) + _y**38*a*exp(4*I*c) + _y**36*a*exp(4*I*c) + _y**34*a*exp(4*I*c) + _y**32*a*exp(4*I*c) + _y**30*a*exp(4*I*c) - 36*_y**30*I*exp(3*I*c) - 35.0*_y**29*I*exp(3*I*c) + _y**28*a*exp(4*I*c) - 32*_y**28*I*exp(3*I*c) - 30*_y**27*I*exp(3*I*c) + _y**26*a*exp(4*I*c) - 27.0*_y**26*I*exp(3*I*c) - 24*_y**25*I*exp(3*I*c) + _y**24*a*exp(4*I*c) - 20*_y**24*I*exp(3*I*c) - 18*_y**23*I*exp(3*I*c) + _y**22*a*exp(4*I*c) - 13.0*_y**22*I*exp(3*I*c) - 11.0*_y**21*I*exp(3*I*c) - 20*_y**20*a*exp(2*I*c) + 11.0*_y**19*I*exp(I*c) + _y**18*a + 13.0*_y**18*I*exp(I*c) + 18*_y**17*I*exp(I*c) + _y**16*a + 20*_y**16*I*exp(I*c) + 24*_y**15*I*exp(I*c) + _y**14*a + 27.0*_y**14*I*exp(I*c) + 30*_y**13*I*exp(I*c) + _y**12*a + 32*_y**12*I*exp(I*c) + 35.0*_y**11*I*exp(I*c) + _y**10*a + 36*_y**10*I*exp(I*c) + _y**8*a + _y**6*a + _y**4*a + _y**2*a + a
```

Now, I'm a bit of an idiot, but I don't think this system can be considered linear. If it can, then the result of the was 

```
>>> sympy.linsolve([partial_a, partial_b, partial_c],[a,b,c])
{(0, b, c)}
>>>
```

Which isn't helpful.
