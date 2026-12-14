# 11097: Cannot integrate r/((r + 1)*sqrt(-r**2 + 1)). Mathematica can

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11097](https://github.com/sympy/sympy/issues/11097) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2016-05-10 |
| **Updated** | 2019-03-17 |

## Body

```
hest = r/((r + 1)*sqrt(-r*r + 1))
integrate(hest.expand(),r)
```

output: 

```
Out[12]:
Integral(r/(sqrt(-r + 1)*(r + 1)**(3/2)), r)
```

Mathematica yields: 

\frac{\sqrt{1-r^2}}{r+1}+\sin ^{-1}(r)

The version of the notebook server is 4.1.0 and is running on:
Python 3.5.1 |Anaconda 4.0.0 (64-bit)| (default, Dec  7 2015, 11:16:01) 
[GCC 4.4.7 20120313 (Red Hat 4.4.7-1)]

Current Kernel Information:

Python 3.5.1 |Anaconda 4.0.0 (64-bit)| (default, Dec  7 2015, 11:16:01) 
Type "copyright", "credits" or "license" for more information.

IPython 4.1.2 -- An enhanced Interactive Python.
?         -> Introduction and overview of IPython's features.
%quickref -> Quick reference.
help      -> Python's own help system.
object?   -> Details about 'object', use 'object??' for extra details.

