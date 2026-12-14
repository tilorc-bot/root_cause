# 3571: use numerical solver automatically?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#3571](https://github.com/sympy/sympy/issues/3571) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2007-11-27 |
| **Updated** | 2021-04-12 |

## Body

bc.. This is taken from: http://trac.sagemath.org/sage_trac/ticket/1235 In [1]: e = exp(1)

In [2]: t = Symbol("t")

In [3]: a = 0.004_(8_e**(-300_t) -
8_e**(-1200_t))_(720000_e__(-300_t)-11520000_e__(-1200_t)) +
0.004_(9600_e**(-1200_t) - 2400_e**(-300_t))_*2

In [4]: a
Out[4]: 
                                                                 2  
                                 ⎛        -300_t         -1200_t⎞    ⎛  
0.004000000000000000083266726847_⎝- 2400_ℯ       + 9600*ℯ       ⎠  + ⎝- 115200

```
-1200*t           -300*t⎞ ⎛                                   -1200*t     
```

00_ℯ        + 720000_ℯ      ⎠_⎝- 0.03200000000000000066613381478_ℯ        + 0.

```
                           -300*t⎞
```

03200000000000000066613381478*ℯ      ⎠
## In [5]: solve(a==0, t)

Not a polynomial equation. Can't solve it, yet.Traceback (most recent call
last)

/home/ondra/sympy/<ipython console> 

/home/ondra/sympy/sympy/solvers/solvers.py in solve(eq, syms, simplified)
     73             solutions = list(set(roots(equ, syms[0])))
     74         except PolynomialException:
---> 75             raise "Not a polynomial equation. Can't solve it, yet."
     76 
     77         if simplified == True:

Not a polynomial equation. Can't solve it, yet.: None

But it should call the iterative solver to return at least an approximative
answer. Or it should return some kind of RootOf() or something, so that the
user can manipulate with the answer further.

p. Original issue for "#3571":https://github.com/sympy/sympy/issues/3571: "http://code.google.com/p/sympy/issues/detail?id=472":http://code.google.com/p/sympy/issues/detail?id=472

p. Original author: "https://code.google.com/u/104039945248245758823/":https://code.google.com/u/104039945248245758823/

