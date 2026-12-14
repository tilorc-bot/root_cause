# 23685: should `difftable` battery be included

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23685](https://github.com/sympy/sympy/issues/23685) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2022-06-26 |
| **Updated** | 2022-06-26 |

## Body

I can't seem to find it now, but somewhere I saw a `difftable` routine. I wonder if this little help might go in iterables. Or should `diff` itself allow for list input? (guessing not...)

```python
def diff(l, n=1, b=1):
    """return nth centered difference of items in list l

    Examples
    ========

    >>> from sympy import var
    >>> from sympy.abc import x
    >>> diff(var('x:3'), 2)
    [x0 - 2*x1 + x2]
    >>> p = [x**3+2*x**2-7 for i in range(10)]
    >>> diff(p, 4)
    [0, 0, 0, 0, 0, 0]
    >>> diff(p, 3)
    [6, 6, 6, 6, 6, 6, 6]
    >>> diff(p, 1)
    [3, 13, 29, 51, 79, 113, 153, 199, 251]
    """
    assert len(l) > n
    for do in range(n):
        l = [l[i]-l[i-1] for i in range(1,len(l))]
```
