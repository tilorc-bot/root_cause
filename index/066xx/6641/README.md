# 6641: Pylab inline plotting disabled by sympy.interactive.ipythonprinting.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6641](https://github.com/sympy/sympy/issues/6641) |
| **State** | open |
| **Labels** | `Bug`, `IPython`, `imported`, `plotting` |
| **Opened** | 2012-12-01 |
| **Updated** | 2021-11-19 |

## Body

```
In the ipython notebook

(1) has the expected behavior while (2) does not display the inline plot. 

(1) 
    In [1]: %pylab inline
            %load_ext sympy.interactive.ipythonprinting
            plot(linspace(0.0,1.0,10), linspace(0.0,1.0,10))

(2)
    In [1]: %load_ext sympy.interactive.ipythonprinting
            %pylab inline
            plot(linspace(0.0,1.0,10), linspace(0.0,1.0,10))

Thanks for this great piece of software!
```

Original issue for #6641: http://code.google.com/p/sympy/issues/detail?id=3542
Original author: https://code.google.com/u/102212202545902308399/

