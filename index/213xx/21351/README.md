# 21351: recognize `eq = sin(real) + 1` as nonnegative

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21351](https://github.com/sympy/sympy/issues/21351) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-04-19 |
| **Updated** | 2021-05-19 |

## Body

This is a special case when a determination  of being nonnegative can be made. I think it would have to be a special check for this pattern `(sin or cos + number)` where `(number - 1)` is nonnegative.  See [here](https://stackoverflow.com/a/67155019/1089161) for an example.

A workaround is something like this:
```python
>>> def trig_nonneg(q):
...   t = [i for i in q.atoms(cos, sin, tanh) if i.is_real]
...   reps = dict(zip(t,[Dummy(nonnegative=1)-1 for i in t]))
...   qs = q.xreplace(reps)
...   return qs.xreplace({v+1:k+1 for k,v in reps.items()})
...
>>> q  # where L and t are real
sqrt(Abs(cos(2*L*t)/(sin(2*L*t) + 1))**2 + 1)
>>> trig_nonneg(q)
sqrt(1 + cos(2*L*t)**2/(sin(2*L*t) + 1)**2)
```


