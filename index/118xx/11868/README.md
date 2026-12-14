# 11868: diff(f(x), x).is_real should be True if f(x).is_real is True

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11868](https://github.com/sympy/sympy/issues/11868) |
| **State** | open |
| **Labels** | `Needs Decision`, `assumptions`, `functions` |
| **Opened** | 2016-11-17 |
| **Updated** | 2020-04-02 |

## Body

```
In [70]: f(x).is_real
Out[70]: True

In [71]: diff(f(x), x).is_real
```

`f` is defined like 

```
class f(Function):
    is_real = True
```

I thought I remember reporting this before, but I couldn't find the issue. 
