# 29064: Piecewise functions inside of definite integral causes really long hang.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29064](https://github.com/sympy/sympy/issues/29064) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `integrals`, `logic` |
| **Opened** | 2026-01-31 |
| **Updated** | 2026-01-31 |

## Body

Hello! I am still pretty new to sympy, so I am not sure if I am doing something wrong, but I just can't seem to find a function / get this to work for the life of me.

I have a custom function called `basis_1d` which is just a simple [triangular function](https://en.wikipedia.org/wiki/Triangular_function) that scales it self between three points:

```python
def line(x, x1, y1, x2, y2):
    return (x - x1) * (y2 - y1) / (x2 - x1) + y1
def slope(x1, y1, x2, y2):
    return (y2 - y1) / (x2 - x1)

class basis_1d(Function):
    def doit(self, **hints):
        x = self.args[0] 
        x0 = self.args[1]
        x1 = self.args[2]
        x2 = self.args[3]
        return UnevaluatedExpr(Piecewise((0, x<x0), (line(x, x0, 0, x1, 1), x<x1), (line(x, x1, 1, x2, 0), x<x2), (0, True)))
        
    def fdiff(self, argindex=1, **kwargs):
        x = self.args[0] 
        x0 = self.args[1]
        x1 = self.args[2]
        x2 = self.args[3]
        return UnevaludatedExpr(Piecewise((0, x<x0), (slope(x0, 0, x1, 1), x<x1), (slope(x1, 1, x2, 0), x<x2), (0, True)))
```

When I try to use this function with some points that don't overlap, take the derivative, multiply them, and then integrate it over a domain they are both defined in, the code hangs for a very long time:

```python
var('x', real='True')
basis_1 = Derivative(basis_1d(x, 0.375, 0.5, 0.625), x).doit()
basis_2 = Derivative(basis_1d(x, 0.625, 0.75, 0.875), x).doit()
display(basis_1)
display(basis_2)
display(basis_1 * basis_2)
display(integrate((basis_1 * basis_2), (x, 0, 1)))
```

The cell outputs:

$` \begin{cases} 0 & \text{for}\: x < 0.375 \\8.0 & \text{for}\: x < 0.5 \\ -8.0 & \text{for}\: x < 0.625 \\0 & \text{otherwise} \end{cases} `$

$` \begin{cases} 0 & \text{for}\: x < 0.625 \\ 8.0 & \text{for}\: x < 0.75 \\ -8.0 & \text{for}\: x < 0.875 \\0 & \text{otherwise} \end{cases} `$

$` \left(\begin{cases} 0 & \text{for}\: x < 0.375 \\8.0 & \text{for}\: x < 0.5 \\ -8.0 & \text{for}\: x < 0.625 \\0 & \text{otherwise} \end{cases}\right) \left(\begin{cases} 0 & \text{for}\: x < 0.625 \\8.0 & \text{for}\: x < 0.75 \\ -8.0 & \text{for}\: x < 0.875 \\0 & \text{otherwise} \end{cases}\right) `$

Then proceeds to hang indefinitely.

When I interrupt the cell, it gives the error:

```
---------------------------------------------------------------------------
KeyboardInterrupt                         Traceback (most recent call last)
Cell In[257], line 7
      5 display(latex(basis_2))
      6 display(latex(basis_1 * basis_2))
----> 7 display(integrate((basis_1 * basis_2), (x, 0, 1)))

File /mnt/nvmessd/Projects/PythonProjects/miniforge3/envs/sage/lib/python3.12/site-packages/sympy/integrals/integrals.py:1575, in integrate(meijerg, conds, risch, heurisch, manual, *args, **kwargs)
   1572 integral = Integral(*args, **kwargs)
   1574 if isinstance(integral, Integral):
-> 1575     return integral.doit(**doit_flags)
   1576 else:
   1577     new_args = [a.doit(**doit_flags) if isinstance(a, Integral) else a
   1578         for a in integral.args]

File /mnt/nvmessd/Projects/PythonProjects/miniforge3/envs/sage/lib/python3.12/site-packages/sympy/integrals/integrals.py:506, in Integral.doit(self, **hints)
    504 if reps:
    505     undo = {v: k for k, v in reps.items()}
--> 506     did = self.xreplace(reps).doit(**hints)
    507     if isinstance(did, tuple):  # when separate=True
    508         did = tuple([i.xreplace(undo) for i in did])

File /mnt/nvmessd/Projects/PythonProjects/miniforge3/envs/sage/lib/python3.12/site-packages/sympy/integrals/integrals.py:718, in Integral.doit(self, **hints)
    716 try:
    717     evalued = Add(*others)._eval_interval(x, a, b)
--> 718     evalued_pw = piecewise_fold(Add(*piecewises))._eval_interval(x, a, b)
    719     function = uneval + evalued + evalued_pw
    720 except NotImplementedError:
    721     # This can happen if _eval_interval depends in a
    722     # complicated way on limits that cannot be computed

File /mnt/nvmessd/Projects/PythonProjects/miniforge3/envs/sage/lib/python3.12/site-packages/sympy/functions/elementary/piecewise.py:546, in Piecewise._eval_interval(self, sym, a, b, _first)
    542         return rv
    544 # handle a Piecewise with lo <= hi and no x-independent relationals
    545 # -----------------------------------------------------------------
--> 546 ok, abei = self._intervals(x)
    547 if not ok:
    548     from sympy.integrals.integrals import Integral

File /mnt/nvmessd/Projects/PythonProjects/miniforge3/envs/sage/lib/python3.12/site-packages/sympy/functions/elementary/piecewise.py:671, in Piecewise._intervals(self, sym, err_on_Eq)
    669 cond = to_cnf(cond)
    670 if isinstance(cond, And):
--> 671     cond = distribute_or_over_and(cond)
    673 if isinstance(cond, Or):
    674     expr_cond.extend(
    675         [(i, expr, o) for o in cond.args
    676         if not isinstance(o, Eq)])

File /mnt/nvmessd/Projects/PythonProjects/miniforge3/envs/sage/lib/python3.12/site-packages/sympy/logic/boolalg.py:1585, in distribute_or_over_and(expr)
   1569 def distribute_or_over_and(expr):
   1570     """
   1571     Given a sentence ``expr`` consisting of conjunctions and disjunctions
   1572     of literals, return an equivalent sentence in DNF.
   (...)
   1583 
   1584     """
-> 1585     return _distribute((expr, Or, And))

File /mnt/nvmessd/Projects/PythonProjects/miniforge3/envs/sage/lib/python3.12/site-packages/sympy/logic/boolalg.py:1619, in _distribute(info)
   1617         return info[0]
   1618     rest = info[2](*[a for a in info[0].args if a is not conj])
-> 1619     return info[1](*list(map(_distribute,
   1620                              [(info[2](c, rest), info[1], info[2])
   1621                               for c in conj.args])), remove_true=False)
   1622 elif isinstance(info[0], info[1]):
   1623     return info[1](*list(map(_distribute,
   1624                              [(x, info[1], info[2])
   1625                               for x in info[0].args])),
   1626                    remove_true=False)

File /mnt/nvmessd/Projects/PythonProjects/miniforge3/envs/sage/lib/python3.12/site-packages/sympy/logic/boolalg.py:1619, in _distribute(info)
   1617         return info[0]
   1618     rest = info[2](*[a for a in info[0].args if a is not conj])
-> 1619     return info[1](*list(map(_distribute,
   1620                              [(info[2](c, rest), info[1], info[2])
   1621                               for c in conj.args])), remove_true=False)
   1622 elif isinstance(info[0], info[1]):
   1623     return info[1](*list(map(_distribute,
   1624                              [(x, info[1], info[2])
   1625                               for x in info[0].args])),
   1626                    remove_true=False)

    [... skipping similar frames: _distribute at line 1619 (8 times)]

File /mnt/nvmessd/Projects/PythonProjects/miniforge3/envs/sage/lib/python3.12/site-packages/sympy/logic/boolalg.py:1619, in _distribute(info)
   1617         return info[0]
   1618     rest = info[2](*[a for a in info[0].args if a is not conj])
-> 1619     return info[1](*list(map(_distribute,
   1620                              [(info[2](c, rest), info[1], info[2])
   1621                               for c in conj.args])), remove_true=False)
   1622 elif isinstance(info[0], info[1]):
   1623     return info[1](*list(map(_distribute,
   1624                              [(x, info[1], info[2])
   1625                               for x in info[0].args])),
   1626                    remove_true=False)

File /mnt/nvmessd/Projects/PythonProjects/miniforge3/envs/sage/lib/python3.12/site-packages/sympy/logic/boolalg.py:1620, in _distribute(info)
   1617         return info[0]
   1618     rest = info[2](*[a for a in info[0].args if a is not conj])
   1619     return info[1](*list(map(_distribute,
-> 1620                              [(info[2](c, rest), info[1], info[2])
   1621                               for c in conj.args])), remove_true=False)
   1622 elif isinstance(info[0], info[1]):
   1623     return info[1](*list(map(_distribute,
   1624                              [(x, info[1], info[2])
   1625                               for x in info[0].args])),
   1626                    remove_true=False)

File /mnt/nvmessd/Projects/PythonProjects/miniforge3/envs/sage/lib/python3.12/site-packages/sympy/core/operations.py:536, in LatticeOp.__new__(cls, *args, **options)
    529 args = (_sympify_(arg) for arg in args)
    531 try:
    532     # /!\ args is a generator and _new_args_filter
    533     # must be careful to handle as such; this
    534     # is done so short-circuiting can be done
    535     # without having to sympify all values
--> 536     _args = frozenset(cls._new_args_filter(args))
    537 except ShortCircuit:
    538     return sympify(cls.zero)

File /mnt/nvmessd/Projects/PythonProjects/miniforge3/envs/sage/lib/python3.12/site-packages/sympy/logic/boolalg.py:619, in And._new_args_filter(cls, args)
    617 newargs = []
    618 rel = set()
--> 619 for x in ordered(args):
    620     if x.is_Relational:
    621         c = x.canonical

File /mnt/nvmessd/Projects/PythonProjects/miniforge3/envs/sage/lib/python3.12/site-packages/sympy/core/sorting.py:312, in ordered(seq, keys, default, warn)
    309         if len(u) > 1:
    310             raise ValueError(
    311                 'not enough keys to break ties: %s' % u)
--> 312 yield from value

File /mnt/nvmessd/Projects/PythonProjects/miniforge3/envs/sage/lib/python3.12/site-packages/sympy/core/sorting.py:312, in ordered(seq, keys, default, warn)
    309         if len(u) > 1:
    310             raise ValueError(
    311                 'not enough keys to break ties: %s' % u)
--> 312 yield from value

File /mnt/nvmessd/Projects/PythonProjects/miniforge3/envs/sage/lib/python3.12/site-packages/sympy/core/sorting.py:294, in ordered(seq, keys, default, warn)
    292         keys = []
    293     for a in seq:
--> 294         d[f(a)].append(a)
    295 else:
    296     if not default:

File /mnt/nvmessd/Projects/PythonProjects/miniforge3/envs/sage/lib/python3.12/site-packages/sympy/core/sorting.py:127, in default_sort_key(item, order)
    124 from .singleton import S
    126 if isinstance(item, Basic):
--> 127     return item.sort_key(order=order)
    129 if iterable(item, exclude=str):
    130     if isinstance(item, dict):

File /mnt/nvmessd/Projects/PythonProjects/miniforge3/envs/sage/lib/python3.12/site-packages/sympy/core/cache.py:69, in __cacheit.<locals>.func_wrapper.<locals>.wrapper(*args, **kwargs)
     66 def func_wrapper(func):
     67     cfunc = lru_cache(maxsize, typed=True)(func)
---> 69     @wraps(func)
     70     def wrapper(*args, **kwargs):
     71         try:
     72             retval = cfunc(*args, **kwargs)

KeyboardInterrupt: 
```

It seems to get into a loop in the _distribute function for boolean algebra. I am not sure if maybe it has to do with the conditions touching at a singular point, but it does seem like it has something to do with it combining the functions maybe? I have since deleted it, but I do recall at some points when it would to try to combine the piecewise functions, the first condition would be extremely long and it would have a lot of redundancy, but I can't remember what I did to cause that. 

If need be, I can try to run a debugger, and see if I can find where / how it is getting stuck, but that will have to be for tomorrow, because my brain is just a little too toast right now.

I am running sympy 1.14.0 on Fedora 42 with python 3.12 inside a jupyter notebook. 

Thank you so much for your time and any guidance :-).
