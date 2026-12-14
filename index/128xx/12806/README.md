# 12806: `.match()` bug

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12806](https://github.com/sympy/sympy/issues/12806) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2017-06-25 |
| **Updated** | 2019-03-06 |

## Body

```python
>>> from sympy.abc import x, a, b
>>> w_ = Wild('w')
>>> p_ = Wild('p')
>>> n_ = Wild('n', exclude=[x])
>>> m_ = Wild('m', exclude=[x])
>>> u_ = Wild('u')
>>> v_ = Wild('v')
>>> b_ = Wild('b', exclude=[x])
>>> a_ = Wild('a', exclude=[x])
>>> pattern = a_**m_*u_ + a_**n_*v_ + a_**p_*w_
>>> sub = a + b*x
>>> sub.match(pattern)
{w_: x, a_: b, p_: 1, v_: a, n_: 0, u_: 0}
```

`.match()` does not give the substitution for `m_`
