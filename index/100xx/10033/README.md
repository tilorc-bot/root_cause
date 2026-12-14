# 10033: wrong answer by Inequality solver , from sympy.solvers.inequalities import solve_univariate_inequality

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10033](https://github.com/sympy/sympy/issues/10033) |
| **State** | open |
| **Labels** | `sets`, `simplify`, `solvers.solveset` |
| **Opened** | 2015-10-24 |
| **Updated** | 2019-03-20 |

## Body

I  found some **trigonometric inequalities**  

```
>>> solve_univariate_inequality(sin(x) > 0.709,x)
0.788079176244539 ≤ x ∧ x < 2.35351347734525
```

means π/4 < x < 3π/4 Answer within interval (0, π)
so correct answer should be greater than π/4  means(0.788079176244539 ) _not greater than or equal_.
Extended answers is : π/4 + 2k.π < x < 3 π/4 + 2k.π ,where k = 0,1,2,..
so it is returning  answer within interval (0,π) only.
Is there a way to get extended answer  and answer within certain intervals ?
I tested with more examples which have same type of problem.

Even some equations give wrong answers like : 

```
>>> solve_univariate_inequality(sin(x) + sin(3*x) + sin(2*x) < 0,x)
-∞ < x ∧ x < 0
```

Solution set of the trig inequality must be : (π/2 , 2π/3) and (π , 4π/3) and (3π/2 , 2π)

these are the few simple cases ,I found similar problem in few more cases.  

