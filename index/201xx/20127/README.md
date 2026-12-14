# 20127: Cannot use subs to substitute indexed element in Sum of IndexedBase

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20127](https://github.com/sympy/sympy/issues/20127) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2020-09-21 |
| **Updated** | 2021-01-04 |

## Body

There appears to be a bug in concrete/expr_with_limits.py which prevents substitution of IndexedBase elements.

Version: 1.6.2

Code to reproduce:

```python

from sympy import symbols, IndexedBase, Sum

M, N = symbols('M N', integer=True, nonnegative=True)
m, n = symbols('m n', integer=True, nonnegative=True)

A = IndexedBase('A', shape=(M,N))
B = IndexedBase('B', shape=(M,N))

def subs_sum(expr, old, new):
    """ Expected functionality """
    func, limits = expr.function, expr.limits
    return expr.func(func.subs(old, new), limits)

before = Sum(A[m,n], (m,0,M))
after = before.subs(A[m,n], B[m,n])
expected = subs_sum(before, A[m,n], B[m,n])

print(f'Before:   {before}')    # Before:   Sum(A[m, n], (m, 0, M))
print(f'After:    {after}')     # After:    Sum(A[m, n], (m, 0, M))          No Substitution!
print(f'Expected: {expected}')  # Expected: Sum(B[m, n], (m, 0, M))
```

The issue seems to be in ExprWithLimits._eval_subs. It looks like sub_into_func is set to false as there are shared free variables with the new expression and the limits of the sum.

The change should be relatively simple, but I'm not familiar enough with the code base to modify this. 
