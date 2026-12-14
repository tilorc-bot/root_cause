# 27528: Performance issue when solving expressions with log in them

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27528](https://github.com/sympy/sympy/issues/27528) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-01-29 |
| **Updated** | 2025-01-29 |

## Body

sympy 1.13.3
python 3.9.5

The below discussion resulted in an easy-to-reproduce sample expression which exposes a performance issue:
```
In [39]: e = 1000000000*log(10)/(1000000000*z - 1123456789*log(x))

In [40]: e
Out[40]:
       1000000000⋅log(10)
────────────────────────────────
1000000000⋅z - 1123456789⋅log(x)

In [41]: simplify(e)
^C---------------------------------------------------------------------------
KeyboardInterrupt
```
The simplify will never complete since it tries to evaluate 10**1000000000. Thanks to @oscarbenjamin for the help.


### Discussed in https://github.com/sympy/sympy/discussions/27527

<div type='discussions-op-text'>

<sup>Originally posted by **GitRay** January 29, 2025</sup>
Hi, there. I have a relatively simple expression which is trivial to solve:
```
import sympy
import timeit

eq = sympy.sympify('Eq(Y, C + log(10)/(A*log(X) - B))')
results = sympy.solve(eq, 'C')
print(results)
```

> [(A*Y*log(X) - B*Y - log(10))/(A*log(X) - B)]


Now, if I start swapping in Floats for "A", I expect it should still be trivial to solve, but I find that as the number of significant digits increases in this Float, the solve time grows exponentially:

```
# original coefficient:
# A = 0.000954715732387371
new_eq = eq.subs({'A': 0.00095})
print(new_eq)
print(timeit.timeit(lambda: sympy.solve(new_eq, 'C'), number=10))
new_eq = eq.subs({'A': 0.000954})
print(new_eq)
print(timeit.timeit(lambda: sympy.solve(new_eq, 'C'), number=10))
new_eq = eq.subs({'A': 0.0009547})
print(new_eq)
print(timeit.timeit(lambda: sympy.solve(new_eq, 'C'), number=10))
```

> Eq(Y, C + log(10)/(-B + 0.00095*log(X)))
> 0.5726286
> Eq(Y, C + log(10)/(-B + 0.000954*log(X)))
> 61.7012318
> Eq(Y, C + log(10)/(-B + 0.0009547*log(X)))
> 38235.2718991

(that last one ran overnight...)

I profiled this and found that the big hit is coming from thousands of calls to "from_man_exp" in libmpf.py.

In my case, I can get good performance by simply passing the rational=False keyword to solve, so I have a workaround. I'm just wondering whether I should submit this as a bug or whether this is expected performance given the implementation?

sympy 1.13.3
python 3.9.5
</div>
