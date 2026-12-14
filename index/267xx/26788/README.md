# 26788: diop_quadratic() much slower than brute force for elliptic cases?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26788](https://github.com/sympy/sympy/issues/26788) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-07-10 |
| **Updated** | 2024-07-17 |

## Body

I'm interested in solving quadratic diophantine equations of the form $Ax^2+Cy^2+Dx+Ey+F=0$, which has been covered in the present `diop_quadratic()`. I'm only concerned about those elliptic cases, when we may assume $A,C>0$ without loss of generality. However, surprisingly I found that the time cost for `diop_quadratic()` is much higher than even brute force. 
Here's my attempt. Some basic algebra computations will give
$$Ax^2+Cy^2+Dx+Ey+F=0\iff A\left(x+\frac{D}{2A}\right)^2+C\left(y+\frac{E}{2C}\right)^2=\frac{D^2}{4A}+\frac{E^2}{4C}-F.$$
By setting $G=\frac{D^2}{4A}+\frac{E^2}{4C}-F$, the diophantine equation has solution only if
$$G\ge0,\quad\left|x+\frac{D}{2A}\right|\le\sqrt{G/A}.$$
So I loop through all the integers within the interval $I_x=\left[-\frac{D}{2A}-\sqrt{G/A},-\frac{D}{2A}+\sqrt{G/A}\right]$ for the variable $x$. For each possible $x_0\in I_x$, we may solve directly for $y$:
$$y=\frac{1}{2C}\left(-E\pm\left(E^2-4C(Ax_0^2+Dx_0+F)\right)^{1/2}\right).$$
Here's my testing code:
```python
import timeit
import math
import random

import sympy as sp
from sympy.core.intfunc import integer_nthroot
from sympy.abc import x, y


def my_solver(A, C, D, E, F):
    sol = set()
    bdx = -D / 2 / A
    bdy = -E / 2 / C
    G = bdx**2 * A + bdy**2 * C - F
    if G < 0:
        return sol
    tmp = (G / A)**.5
    bdx = bdx - tmp, bdx + tmp

    for x_val in range(math.ceil(bdx[0]), math.floor(bdx[1]) + 1):
        s, ok = integer_nthroot(E**2 - 4 * C * (A * x_val**2 + D * x_val + F), 2)
        if not ok:
            continue
        if (-E + s) % (2 * C) == 0:
            sol.add((x_val, (-E + s) // (2 * C)))
        if (-E - s) % (2 * C) == 0:
            sol.add((x_val, (-E - s) // (2 * C)))
    return sol


def init_coeff(MAXN: int, has_solution=True):
    A = random.randint(1, MAXN)
    C = random.randint(1, MAXN)
    D = random.randint(-MAXN, MAXN)
    E = random.randint(-MAXN, MAXN)

    if has_solution:
        x_val = random.randint(-100, 100)
        y_val = random.randint(-100, 100)
        F = -(A * x_val**2 + C * y_val**2 + D * x_val + E * y_val)
    else:
        F = random.randint(-MAXN, MAXN)
    return A, C, D, E, F


def test_diophantine(MAXN: int, has_solution=True):
    A, C, D, E, F = init_coeff(MAXN, has_solution)
    eq = A * x**2 + C * y**2 + D * x + E * y + F
    sol = sp.diophantine(eq)


def test_my_solver(MAXN: int, has_solution=True):
    A, C, D, E, F = init_coeff(MAXN, has_solution)
    sol = my_solver(A, C, D, E, F)


for N in [10, 100, 1000, 10000, 100000]:
    print(f'{N=}')
    print(timeit.timeit(f'test_diophantine(MAXN={N},has_solution=True)', globals=globals(), number=100))
    print(timeit.timeit(f'test_my_solver(MAXN={N},has_solution=True)', globals=globals(), number=100))
    print(timeit.timeit(f'test_diophantine(MAXN={N},has_solution=False)', globals=globals(), number=100))
    print(timeit.timeit(f'test_my_solver(MAXN={N},has_solution=False)', globals=globals(), number=100))
```
and the console gives
```
N=10
1.209278226015158
0.018271057051606476
1.002082521095872
0.0006422060541808605
N=100
1.3860287650022656
0.021187788923271
1.2392845209687948
0.0006663079839199781
N=1000
1.4981990909436718
0.023980443947948515
1.3728145860368386
0.0007725900504738092
N=10000
1.7577441249741241
0.022286706021986902
1.4075932160485536
0.0007398190209642053
N=100000
1.9646864810492843
0.023049714975059032
1.522575442912057
0.0008898930391296744
```
which means my custom solver (brute force) is ~100x faster than `diop_quadratic()` when there exists at least one solution, and ~2000x faster when the existence of solution is not guaranteed.

I'm not sure if the superiority may fail for certain special cases, but at least when people want to do some kind of massive search for quadratic equations with solutions, this might help. Also, I suppose that similar operations may be applied to arbitrary elliptic quadratic equations since I only explicitly derive the bound for $x$.
