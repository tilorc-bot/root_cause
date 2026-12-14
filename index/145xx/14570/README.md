# 14570: StopIteration when simplifying expression involving nested sums

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14570](https://github.com/sympy/sympy/issues/14570) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2018-03-27 |
| **Updated** | 2019-02-26 |

## Body

The following code should print `0` but actually raises a StopIteration:

```python
from sympy import sin, simplify, Sum
from sympy.abc import j, k, b

x = Sum(j, (j, 0, 0))

y = x + sin(x) * b

# Should print 0
print(simplify(Sum(y, (k, 0, 0))))
```

When run on Python 3.6.0 on Linux with sympy from master as of e2757bc I get the following traceback:

```python-traceback
  File "../stopiter.py", line 9, in <module>
    print(simplify(Sum(y, (k, 0, 0))))
  File "/home/david/scratch/sympy/sympy/simplify/simplify.py", line 521, in simplify
    return expr._eval_simplify(ratio=ratio, measure=measure)
  File "/home/david/scratch/sympy/sympy/concrete/summations.py", line 305, in _eval_simplify
    result = Add(sum_combine(s_t), *o_t)
  File "/home/david/scratch/sympy/sympy/simplify/simplify.py", line 703, in sum_combine
    temp = sum_add(s_term1, s_term2, method)
  File "/home/david/scratch/sympy/sympy/simplify/simplify.py", line 763, in sum_add
    rself = __refactor(self)
  File "/home/david/scratch/sympy/sympy/simplify/simplify.py", line 758, in __refactor
    sumv = next(x for x in args if isinstance(x, Sum))
StopIteration
```

Adding a `doit()` to either `Sum` makes it print the correct answer.
