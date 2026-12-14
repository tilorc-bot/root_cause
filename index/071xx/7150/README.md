# 7150: xreplace and Transform doesn't go deep enough

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7150](https://github.com/sympy/sympy/issues/7150) |
| **State** | open |
| **Labels** | `core`, `imported` |
| **Opened** | 2013-10-11 |
| **Updated** | 2021-11-19 |

## Body

I thought this used to work. I had this pasted into a thread in the mailing list from a while ago:
```
In [7]: a = sin(sin(x) + y) + sin(z)

In [8]: from sympy.core.rules import Transform

In [11]: a.xreplace(Transform(lambda x: cos(x.args[0]), lambda x:
isinstance(x, sin)))
Out[11]: cos(z) + cos(y + cos(x))
```
But now, I get
```
In [1]: In [7]: a = sin(sin(x) + y) + sin(z)

In [2]:

In [2]: In [8]: from sympy.core.rules import Transform

In [3]:

In [3]: In [11]: a.xreplace(Transform(lambda x: cos(x.args[0]), lambda x:
   ...: isinstance(x, sin)))
Out[3]: cos(z) + cos(y + sin(x))
```
i.e., it doesn't replace the inner sin(x). It doesn't work in 0.7.3 or 0.7.2, so I don't know where it started and stopped working.
