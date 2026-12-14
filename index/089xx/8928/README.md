# 8928: default_sort_key puts x before sqrt(x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8928](https://github.com/sympy/sympy/issues/8928) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2015-02-01 |
| **Updated** | 2019-03-22 |

## Body

If default_sort_key is being used to sort expressions according to complexity, it fails in this case:

``` python
>>> default_sort_key
<function default_sort_key at 0x01942CF0>
>>> f=_
>>> f(x)
((2, 0, 'Symbol'), (1, ('x',)), ((1, 0, 'Number'), (0, ()), (), 1), 1)
>>> f(sqrt(x))
((2, 0, 'Symbol'), (1, ('x',)), ((1, 0, 'Number'), (0, ()), (), 1/2), 1)
```

ordered works, however:

```
>>> list(ordered((sqrt(x),x)))
[x, sqrt(x)]
```

default_sort_key should be fixed or ordered should be used
### update

---

A note has been added to `default_sort_key`'s docstring. Now existing code that uses it should be checked to make sure that "canonical sorting" is ok and that "ordered sorting" was not intended.

