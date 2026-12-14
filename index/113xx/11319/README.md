# 11319: How to evaluate a definite integral when to_sympy() fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11319](https://github.com/sympy/sympy/issues/11319) |
| **State** | open |
| **Labels** | `holonomic` |
| **Opened** | 2016-06-29 |
| **Updated** | 2016-07-21 |

## Body

```
In [24]: meijerint_definite((x + 1)**3*exp(-x), x, 0, oo)
Out[24]: (16, True)

In [25]: from_sympy((x + 1)**3*exp(-x)).integrate((x, 0, oo))
---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
<ipython-input-25-ea300438c90e> in <module>()
----> 1 from_sympy((x + 1)**3*exp(-x)).integrate((x, 0, oo))

/home/certik/repos/sympy/sympy/holonomic/holonomic.pyc in integrate(self, limits)
    597         # if the upper limits is a Number, a numerical value will be returned
    598         elif S(b).is_Number:
--> 599             return HolonomicFunction(self.annihilator * D, self.x, a, y0).evalf(b)
    600 
    601         return HolonomicFunction(self.annihilator * D, self.x)

/home/certik/repos/sympy/sympy/holonomic/holonomic.pyc in evalf(self, points, method, h, derivatives)
   1272             if a > b:
   1273                 h = -h
-> 1274             n = int((b - a) / h)
   1275             points = [a + h]
   1276             for i in range(n - 1):

/home/certik/repos/sympy/sympy/core/numbers.pyc in __int__(self)
   1035         if self._mpf_ == _mpf_zero:
   1036             return 0
-> 1037         return int(mlib.to_int(self._mpf_))  # uses round_fast = round_down
   1038 
   1039     __long__ = __int__

/home/certik/.hashdist/bld/profile/biae7ec4xnvu/lib/python2.7/site-packages/mpmath/libmp/libmpf.pyc in to_int(s, rnd)
    349     sign, man, exp, bc = s
    350     if (not man) and exp:
--> 351         raise ValueError("cannot convert %s to int" % man)
    352     if exp >= 0:
    353         if sign:

ValueError: cannot convert 0 to int

In [26]: from_sympy((x + 1)**3*exp(-x)).integrate(x)
Out[26]: HolonomicFunction((x - 2)Dx + (x + 1)Dx**2, x), f(0) = 0, f'(0) = 1

In [28]: from_sympy((x + 1)**3*exp(-x)).integrate(x).to_sympy()
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
<ipython-input-28-43af2b680b45> in <module>()
----> 1 from_sympy((x + 1)**3*exp(-x)).integrate(x).to_sympy()

/home/certik/repos/sympy/sympy/holonomic/holonomic.pyc in to_sympy(self)
   1442         """
   1443 
-> 1444         return hyperexpand(self.to_hyper()).simplify()
   1445 
   1446     def change_ics(self, b):

/home/certik/repos/sympy/sympy/holonomic/holonomic.pyc in to_hyper(self)
   1366 
   1367         if not is_hyper:
-> 1368             raise TypeError("The series is not Hypergeometric")
   1369 
   1370         a = r.listofpoly[0]

TypeError: The series is not Hypergeometric
```

We have the antiderivative, we just need to evaluate it at the endpoints. But since to_sympy() fails, the hard part is to figure out if there is a way to still get a symbolic answer for a difference of a holonomic function evaluated at two points (one of which can be infinity).

