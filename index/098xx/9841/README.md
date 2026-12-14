# 9841: manualintegrate((3**x+4**x)/5**x, x) takes long time

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9841](https://github.com/sympy/sympy/issues/9841) |
| **State** | open |
| **Labels** | `integrals.manualintegrate` |
| **Opened** | 2015-08-21 |
| **Updated** | 2020-01-29 |

## Body

```
from sympy.integrals.manualintegrate import manualintegrate
x = symbols('x')
manualintegrate((3**x+4**x)/5**x, x)
```

I'm not even sure if the manualintegrate terminates. The answer should be: https://www.math.ucdavis.edu/~kouba/CalcTwoDIRECTORY/exponsoldirectory/ExponSol2.html#SOLUTION%209

Also if you interrupt it and try it again, you get an error:

``` ---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
<ipython-input-12-a05d0390cb4d> in <module>()
----> 1 manualintegrate((3**x+4**x)/5**x, x)

/Users/mcho421/Projects/sympy/sympy/integrals/manualintegrate.py in manualintegrate(f, var)
   1143     sympy.integrals.integrals.Integral
   1144     """
-> 1145     return _manualintegrate(integral_steps(f, var))

/Users/mcho421/Projects/sympy/sympy/integrals/manualintegrate.py in _manualintegrate(rule)
   1094     evaluator = evaluators.get(rule.__class__)
   1095     if not evaluator:
-> 1096         raise ValueError("Cannot evaluate rule %s" % repr(rule))
   1097     return evaluator(*rule)
   1098 

ValueError: Cannot evaluate rule None
```

Additionally `sympy.integrals.manualintegrate(3**x/5**x, x)` gives a RuntimeError: maximum recursion depth exceeded while calling a Python object

On master (a2f490f8abdd678549a94d84258085f161b84876)

