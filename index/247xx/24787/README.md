# 24787: nonlinsolve() raises 'ConditionSet' object is not iterable

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24787](https://github.com/sympy/sympy/issues/24787) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-02-25 |
| **Updated** | 2023-03-01 |

## Body

I am trying to solve a 2D vector equation (fourbar linkage). Here are my equations:

$$
\displaystyle - r_{1} + r_{2} \cos{\left(\theta_{2}{\left(t \right)} \right)} + r_{3} \cos{\left(\theta_{3}{\left(t \right)} \right)} - r_{4} \cos{\left(\theta_{4}{\left(t \right)} \right)} = 0
$$

$$
\displaystyle r_{2} \sin{\left(\theta_{2}{\left(t \right)} \right)} + r_{3} \sin{\left(\theta_{3}{\left(t \right)} \right)} - r_{4} \sin{\left(\theta_{4}{\left(t \right)} \right)} = 0
$$

I want to solve for $\theta_3(t)$ and $\theta_4(t)$ in terms of $\theta_2(t)$ which I am planning to substitute in later. 

When I use `solve()`, it gets stuck, when I use `nonlinsolve()` it returns:
```
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
Cell In[19], line 1
----> 1 sol = sp.nonlinsolve(vec_eq.to_matrix(N)[0:2], [th3, th4])

File ~\AppData\Local\Programs\Python\Python311\Lib\site-packages\sympy\solvers\solveset.py:3772, in nonlinsolve(system, *symbols)
   3770 if swap:
   3771     soln = nonlinsolve(system, symbols)
-> 3772     return FiniteSet(*[tuple(i.xreplace(swap) for i in s) for s in soln])
   3774 if len(system) == 1 and len(symbols) == 1:
   3775     return _solveset_work(system, symbols)

TypeError: 'ConditionSet' object is not iterable
```
