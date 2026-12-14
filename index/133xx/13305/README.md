# 13305: match() fails with Min/Max and exclude

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13305](https://github.com/sympy/sympy/issues/13305) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2017-09-13 |
| **Updated** | 2019-02-28 |

## Body

When trying to match a wildcard with a multivariate function such as Min and Max, if one of the wildcards exclude a symbol matching fails. See the following example:

```python
>>> x = sympy.Symbol('x')
>>> a = sympy.Wild('a'); b = sympy.Wild('b', exclude=[x]); c = sympy.Wild('c')
>>> sympy.Min(x, 5).match(sympy.Min(a, b))
>>> sympy.Min(x, 5).match(sympy.Min(b, a))
>>> sympy.Min(x, 5).match(sympy.Min(a, c))
{a_: 5, c_: x}
```

Tested on master as well as 1.1.

