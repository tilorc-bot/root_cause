# 13240: rubi_integrate is 7.6x slower than integrate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13240](https://github.com/sympy/sympy/issues/13240) |
| **State** | open |
| **Labels** | `integrals.rubi` |
| **Opened** | 2017-09-02 |
| **Updated** | 2017-09-09 |

## Body

Here is a test case with the current master (96074807d8d003dbd83198d82ee0d5b16390709d) using `isympy`:
```
In [1]: from sympy.integrals.rubi.rubi import rubi_integrate

In [2]: a, b, c, d, e, f, x, m, n, p = symbols('a b c d e f x m n p', real=True,
   ...:  imaginary=False)

In [3]: %time integrate(x**6/(a + b*x)**2, x)
CPU times: user 532 ms, sys: 4 ms, total: 536 ms
Wall time: 536 ms
Out[3]: 
        6          5                   4        3  2    2  3      4     5 
       a        6⋅a ⋅log(a + b⋅x)   5⋅a ⋅x   2⋅a ⋅x    a ⋅x    a⋅x     x  
- ─────────── - ───────────────── + ────── - ─────── + ───── - ──── + ────
     7    8              7             6         5        4       3      2
  a⋅b  + b ⋅x           b             b         b        b     2⋅b    5⋅b 

In [4]: %time rubi_integrate(x**6/(a + b*x)**2, x)
CPU times: user 4.07 s, sys: 20 ms, total: 4.09 s
Wall time: 4.09 s
Out[4]: 
        6           5                   4        3  2    2  3      4     5 
       a         6⋅a ⋅log(a + b⋅x)   5⋅a ⋅x   2⋅a ⋅x    a ⋅x    a⋅x     x  
- ──────────── - ───────────────── + ────── - ─────── + ───── - ──── + ────
   7                      7             6         5        4       3      2
  b ⋅(a + b⋅x)           b             b         b        b     2⋅b    5⋅b 
```
