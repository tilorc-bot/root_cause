# 10609: random variables

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10609](https://github.com/sympy/sympy/issues/10609) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2016-02-16 |
| **Updated** | 2019-03-20 |

## Body

I believe this is a bug:

```
michal@mephist:~$ python
Python 2.7.10 (default, Oct 14 2015, 16:09:02) 
[GCC 5.2.1 20151010] on linux2
Type "help", "copyright", "credits" or "license" for more information.
>>> from sympy.stats import Uniform, E
>>> X = Uniform('x', -1,1)
>>> Y = Uniform('y', -1,1)
>>> Z = (X**2 + Y**2)**0.5
>>> Z
(x**2 + y**2)**0.5
>>> E(Z)
0
```

also when I tried this:

```
michal@mephist:~$ python
Python 2.7.10 (default, Oct 14 2015, 16:09:02) 
[GCC 5.2.1 20151010] on linux2
Type "help", "copyright", "credits" or "license" for more information.
>>> from sympy.stats import Uniform, E
>>> from sympy import sqrt
>>> X = Uniform('x', -1,1)
>>> Y = Uniform('y', -1,1)
>>> Z = sqrt(X**2+Y**2)
>>> Z
sqrt(x**2 + y**2)
>>> E(Z)
```

console did not give any answer (computer was calculating with 100% of CPU but it last longer than 10 minutes (Intel(R) Pentium(R) Dual  CPU  T2390  @ 1.86GHz, 2GB RAM)

