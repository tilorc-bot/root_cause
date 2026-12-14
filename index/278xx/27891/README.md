# 27891: Error when calculating integrals with non-commutative variables

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27891](https://github.com/sympy/sympy/issues/27891) |
| **State** | open |
| **Labels** | `NonCommutative`, `integrals`, `integrals.risch` |
| **Opened** | 2025-04-04 |
| **Updated** | 2025-04-06 |

## Body

I encountered an error when trying to calculate integrals of non-commutative variables.

Let's say we want to integrate the function `f(t)=f0 + f1*t` from 0 to 1. We could write

```
import sympy as sm
t = sm.symbols('t')
f0, f1 = sm.symbols('f0 f1', commutative=True)
class f(sm.Function):
   @classmethod
   def eval(cls, x):
       return f0 + f1*x
print(sm.integrate(f(t), (t, 0, 1)))
```

This code runs correctly and prints `f0 + f1/2`.

This ought to be the same even if `f0` and `f1` are non commutative. However, changing the code to `commutative=False` gives the result

```
Traceback (most recent call last):
  File "test.py", line 11, in <module>
    print(sm.integrate(f(t), (t, 0, 1)))
  File "sympy\integrals\integrals.py", line 1574, in integrate
    return integral.doit(**doit_flags)
  File "sympy\integrals\integrals.py", line 506, in doit
    did = self.xreplace(reps).doit(**hints)
  File "sympy\integrals\integrals.py", line 619, in doit
    antideriv = self._eval_integral(
  File "sympy\integrals\integrals.py", line 962, in _eval_integral
    result, i = risch_integrate(f, x, separate_integral=True,
  File "sympy\integrals\risch.py", line 1809, in risch_integrate
    DE = extension or DifferentialExtension(f, x, handle_first=handle_first,
_integrate
_integrate
    DE = extension or DifferentialExtension(f, x, handle_first=handle_first,
  File "sympy\integrals\risch.py", line 284, in __init__
    self.fa, self.fd = frac_in(self.newf, self.t)
  File "sympy\integrals\risch.py", line 829, in frac_in
    raise ValueError("Could not turn %s into a fraction in %s." % (f, t))
```

[This is Windows 11 with Sympy 1.13.3.]
