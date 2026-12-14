# 11756: integrate don't return constant

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11756](https://github.com/sympy/sympy/issues/11756) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2016-10-23 |
| **Updated** | 2021-02-05 |

## Body

Hi all, well the actual integrate function don't returns the constant:

```
>>> integrate(x, x)
x**2/2
```

obvs, if the user send an interval of integration shouldn't exist the constant.

Well, would be great return a constant with the 'constant' assumption proposed here https://github.com/sympy/sympy/issues/8760
And maybe can choose in the integrate the constant name...

Thx. Cya.

