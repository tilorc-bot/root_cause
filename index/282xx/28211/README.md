# 28211: Infinite loop in finding max_bending_moment() of a zero constant regions.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28211](https://github.com/sympy/sympy/issues/28211) |
| **State** | open |
| **Labels** | `physics.continuum_mechanics` |
| **Opened** | 2025-07-04 |
| **Updated** | 2025-09-10 |

## Body



**Issue in max_bending_moment()
when there is a constant zero region involved in the Bending_moment It is looping infinite and not returning the answer
```
from sympy import symbols, Symbol
from sympy.physics.continuum_mechanics.beam import Beam
E = Symbol('E')
I = Symbol('I')
b = Beam(15, E, I)
r0 = b.apply_support(0, type='pin')
r10 = b.apply_support(10, type='pin')
r15, m15 = b.apply_support(15, type='fixed')
b.apply_rotation_hinge(5)
b.apply_rotation_hinge(12)
b.apply_load(-10, 5, -1)
b.apply_load(-5, 10, 0, 15)
b.solve_for_reaction_loads(r0, r10, r15, m15)
b.plot_bending_moment()
print(b.max_bending_moment())
```

![Image](https://github.com/user-attachments/assets/1af1ddc7-2e2d-4d18-b1f1-6932d7306231)

it is giving the following error after stopping the run
```
---------------------------------------------------------------------------
KeyError                                  Traceback (most recent call last)
File c:\Users\saiba\sympy\sympy\core\assumptions.py:492, in make_property.<locals>.getit(self)
    491 try:
--> 492     return self._assumptions[fact]
    493 except KeyError:

KeyError: 'zero'

During handling of the above exception, another exception occurred:

KeyError                                  Traceback (most recent call last)
File c:\Users\saiba\sympy\sympy\core\assumptions.py:492, in make_property.<locals>.getit(self)
    491 try:
--> 492     return self._assumptions[fact]
    493 except KeyError:

KeyError: 'negative'

During handling of the above exception, another exception occurred:

KeyboardInterrupt                         Traceback (most recent call last)
Cell In[6], line 15
     13 b.solve_for_reaction_loads(r0, r10, r15, m15)
     14 b.plot_bending_moment()
---> 15 print(b.max_bmoment())

File c:\Users\saiba\sympy\sympy\physics\continuum_mechanics\beam.py:1166, in Beam.max_bmoment(self)
   1164     val.append(abs(bending_curve.subs(x, point)))
   1165 points.extend([singularity[i-1], s])
-> 1166 val += [abs(limit(bending_curve, x, singularity[i-1], '+')), abs(limit(bending_curve, x, s, '-'))]
   1167 max_moment = max(val)
   1168 moment_values.append(max_moment)

File c:\Users\saiba\sympy\sympy\series\limits.py:66, in limit(e, z, z0, dir)
     15 def limit(e, z, z0, dir="+"):
     16     """Computes the limit of ``e(z)`` at the point ``z0``.
     17 
     18     Parameters
   (...)     63      limit_seq : returns the limit of a sequence.
     64     """
---> 66     return Limit(e, z, z0, dir).doit(deep=False)

File c:\Users\saiba\sympy\sympy\series\limits.py:336, in Limit.doit(self, **hints)
    334     newz = z
    335 try:
--> 336     coeff, ex = newe.leadterm(newz, cdir=cdir)
    337 except (ValueError, NotImplementedError, PoleError):
    338     # The NotImplementedError catching is for custom functions
    339     from sympy.simplify.powsimp import powsimp

File c:\Users\saiba\sympy\sympy\core\expr.py:3569, in Expr.leadterm(self, x, logx, cdir)
   3567 from .symbol import Dummy
   3568 from sympy.functions.elementary.exponential import log
-> 3569 l = self.as_leading_term(x, logx=logx, cdir=cdir)
   3570 d = Dummy('logx')
   3571 if l.has(log(x)):

File c:\Users\saiba\sympy\sympy\core\cache.py:72, in __cacheit.<locals>.func_wrapper.<locals>.wrapper(*args, **kwargs)
     69 @wraps(func)
     70 def wrapper(*args, **kwargs):
     71     try:
---> 72         retval = cfunc(*args, **kwargs)
     73     except TypeError as e:
     74         if not e.args or not e.args[0].startswith('unhashable type:'):

File c:\Users\saiba\sympy\sympy\core\expr.py:3532, in Expr.as_leading_term(self, logx, cdir, *symbols)
   3530 if x not in self.free_symbols:
   3531     return self
-> 3532 obj = self._eval_as_leading_term(x, logx=logx, cdir=cdir)
   3533 if obj is not None:
   3534     from sympy.simplify.powsimp import powsimp

File c:\Users\saiba\sympy\sympy\core\add.py:1072, in Add._eval_as_leading_term(self, x, logx, cdir)
   1070 incr = S.One
   1071 while res.is_Order:
-> 1072     res = old._eval_nseries(x, n=n0+incr, logx=logx, cdir=cdir).cancel().powsimp().trigsimp()
   1073     incr *= 2
   1074 return res.as_leading_term(x, logx=logx, cdir=cdir)

File c:\Users\saiba\sympy\sympy\core\add.py:507, in Add._eval_nseries(self, x, n, logx, cdir)
    506 def _eval_nseries(self, x, n, logx, cdir=0):
--> 507     terms = [t.nseries(x, n=n, logx=logx, cdir=cdir) for t in self.args]
    508     return self.func(*terms)

File c:\Users\saiba\sympy\sympy\core\expr.py:3477, in Expr.nseries(self, x, x0, n, dir, logx, cdir)
   3475     return self.series(x, x0, n, dir, cdir=cdir)
   3476 else:
-> 3477     return self._eval_nseries(x, n=n, logx=logx, cdir=cdir)

File c:\Users\saiba\sympy\sympy\core\mul.py:2047, in Mul._eval_nseries(self, x, n, logx, cdir)
   2045         if lt == S.Zero:
   2046             return res
-> 2047     res += Order(x**n, x)
   2048 return res

File c:\Users\saiba\sympy\sympy\core\cache.py:72, in __cacheit.<locals>.func_wrapper.<locals>.wrapper(*args, **kwargs)
     69 @wraps(func)
     70 def wrapper(*args, **kwargs):
     71     try:
---> 72         retval = cfunc(*args, **kwargs)
     73     except TypeError as e:
     74         if not e.args or not e.args[0].startswith('unhashable type:'):

File c:\Users\saiba\sympy\sympy\series\order.py:266, in Order.__new__(cls, expr, *args, **kwargs)
    261             expr = exp(e * log(b))
    263 # It would probably be better to handle this somewhere
    264 # else. This is needed for a testcase in which there is a
    265 # symbol with the assumptions zero=True.
--> 266 if expr.is_zero:
    267     expr = S.Zero
    268 else:

File c:\Users\saiba\sympy\sympy\core\assumptions.py:496, in make_property.<locals>.getit(self)
    494 if self._assumptions is self.default_assumptions:
    495     self._assumptions = self.default_assumptions.copy()
--> 496 return _ask(fact, self)

File c:\Users\saiba\sympy\sympy\core\assumptions.py:552, in _ask(fact, obj)
    550 handler_i = handler_map.get(fact_i)
    551 if handler_i is not None:
--> 552     fact_i_value = handler_i(obj)
    554 # If we get a new value for fact_i then we should update our knowledge
    555 # of fact_i as well as any related facts that can be inferred using the
    556 # inference rules connecting the fact_i and any other fact values that
    557 # are already known.
    558 if fact_i_value is not None:

File c:\Users\saiba\sympy\sympy\core\power.py:492, in Pow._eval_is_integer(self)
    490     check = self.func(*self.args)
    491     return check.is_Integer
--> 492 if e.is_negative and b.is_positive and (b - 1).is_positive:
    493     return False
    494 if e.is_negative and b.is_negative and (b + 1).is_negative:

File c:\Users\saiba\sympy\sympy\core\assumptions.py:496, in make_property.<locals>.getit(self)
    494 if self._assumptions is self.default_assumptions:
    495     self._assumptions = self.default_assumptions.copy()
--> 496 return _ask(fact, self)

File c:\Users\saiba\sympy\sympy\core\assumptions.py:552, in _ask(fact, obj)
    550 handler_i = handler_map.get(fact_i)
    551 if handler_i is not None:
--> 552     fact_i_value = handler_i(obj)
    554 # If we get a new value for fact_i then we should update our knowledge
    555 # of fact_i as well as any related facts that can be inferred using the
    556 # inference rules connecting the fact_i and any other fact values that
    557 # are already known.
    558 if fact_i_value is not None:

File c:\Users\saiba\sympy\sympy\core\numbers.py:2127, in Integer._eval_is_prime(self)
   2124 def _eval_is_prime(self):
   2125     from sympy.ntheory.primetest import isprime
-> 2127     return isprime(self)

File c:\Users\saiba\sympy\sympy\ntheory\primetest.py:801, in isprime(n)
    764     return mr(n, [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41])
    766 # We could do this instead at any point:
    767 #if n < 18446744073709551616:
    768 #   return mr(n, [2]) and is_extra_strong_lucas_prp(n)
   (...)    799 
    800 # Classic BPSW from page 1401 of the paper.  See alternate ideas below.
--> 801 return is_strong_bpsw_prp(n)

File c:\Users\saiba\sympy\sympy\external\ntheory.py:618, in is_strong_bpsw_prp(n)
    616 if n % 2 == 0:
    617     return n == 2
--> 618 return _is_strong_prp(n, 2) and _is_strong_selfridge_prp(n)

File c:\Users\saiba\sympy\sympy\external\ntheory.py:317, in _is_strong_prp(n, a)
    315     if a == n - 1:
    316         return True
--> 317     if a == 1:
    318         return False
    319 return False

KeyboardInterrupt:
```
