# 20563: lambdify generated functions fail with unevaluated `Contains` expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20563](https://github.com/sympy/sympy/issues/20563) |
| **State** | open |
| **Labels** | `stats`, `utilities.lambdify` |
| **Opened** | 2020-12-09 |
| **Updated** | 2020-12-11 |

## Body

Stats rv module fails to sample intervals with unevaluated `Contains` expressions. Furthermore, `sample_iter_subs` has regressed functionality between 1.6 and 1.7 (`sympy/stats/rv.py` shows that both `sample_iter_subs` and `sample_iter_lambdify` now perform the same operation, whereas a substitution was performed in 1.6 in `sample_iter_subs` instead).

Minimum code to reproduce:

```python
import sympy as S
from sympy import stats
x = S.Symbol('x')
interval = S.ConditionSet(x, S.Gt(x, 0), S.Interval(-1, 1))
U = stats.Uniform('U', -1, 1)
next(stats.sample(U, interval.contains(U)))
```

This gives the traceback:
```
Traceback (most recent call last):
  File "/home/zach/.local/share/virtualenvs/PostHocExplainerEvaluation-d73ZRPVE/lib/python3.8/site-packages/IPython/core/interactiveshell.py", line 3418, in run_code
    exec(code_obj, self.user_global_ns, self.user_ns)
  File "<ipython-input-6-bb4de631a81f>", line 6, in <module>
    next(stats.sample(U, interval.contains(U)))
  File "/home/zach/.local/share/virtualenvs/PostHocExplainerEvaluation-d73ZRPVE/lib/python3.8/site-packages/sympy/stats/rv.py", line 1220, in return_generator
    gd = given_fn(*args)
  File "<lambdifygenerated-10>", line 4, in _lambdifygenerated
    logical_and.reduce((greater(U, 0),Contains(U, Interval(-1, 1)))))
NameError: name 'Contains' is not defined
```

To mitigate, manually specifying the `sample_iter_subs` function works - except in version 1.7. In version 1.6 the Contains expression would evaluate, but this appears to have regressed in 1.7. I expect other failings where lambdify also fails.
