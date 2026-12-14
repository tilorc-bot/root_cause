# 6690: 'no ordering relation is defined for complex numbers' raised when plotting function involving Max(..)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6690](https://github.com/sympy/sympy/issues/6690) |
| **State** | open |
| **Labels** | `Enhancement`, `imported`, `plotting` |
| **Opened** | 2013-01-13 |
| **Updated** | 2021-11-19 |

## Body

```
doing the following:

    from sympy import *
    x = Symbol('x', real = True)
    plot(Max(x,5), (x,0,10))

raises the following exception:

    Traceback (most recent call last):
      File "<stdin>", line 1, in <module>
      File "/opt/local/Library/Frameworks/Python.framework/Versions/2.7/lib/python2.7/site-packages/sympy/plotting/plot.py", line 1165, in plot
        plots.show()
      File "/opt/local/Library/Frameworks/Python.framework/Versions/2.7/lib/python2.7/site-packages/sympy/plotting/plot.py", line 193, in show
        self._backend.show()
      File "/opt/local/Library/Frameworks/Python.framework/Versions/2.7/lib/python2.7/site-packages/sympy/plotting/plot.py", line 946, in show
        self.process_series()
      File "/opt/local/Library/Frameworks/Python.framework/Versions/2.7/lib/python2.7/site-packages/sympy/plotting/plot.py", line 838, in process_series
        collection = LineCollection(s.get_segments())
      File "/opt/local/Library/Frameworks/Python.framework/Versions/2.7/lib/python2.7/site-packages/sympy/plotting/plot.py", line 461, in get_segments
        f_start = f(self.start)
      File "/opt/local/Library/Frameworks/Python.framework/Versions/2.7/lib/python2.7/site-packages/sympy/plotting/experimental_lambdify.py", line 204, in __call__
        result = self.lambda_func(args)
      File "<string>", line 1, in <lambda>
    TypeError: no ordering relation is defined for complex numbers


while the following works:

    plot(re(Max(x,5)), (x,0,10))

See also https://groups.google.com/d/topic/sympy/nmOUXi4qNao/discussion .

(the platform is OSX 10.7.5, python 2.7.3, sympy 0.7.2)
```

Original issue for #6690: http://code.google.com/p/sympy/issues/detail?id=3591
Original author: https://code.google.com/u/110948886462781940674/
Original owner: https://code.google.com/u/100157245271348669141/

