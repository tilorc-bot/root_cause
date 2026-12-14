# 17331: Min._from_args leads to a printing error (and no args)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17331](https://github.com/sympy/sympy/issues/17331) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2019-08-02 |
| **Updated** | 2019-08-02 |

## Body

```

In [23]: Min._from_args([x, y])
Traceback (most recent call last):

  File "C:\Users\Oscar\Anaconda3\lib\site-packages\IPython\core\formatters.py", line 702, in __call__
    printer.pretty(obj)

  File "C:\Users\Oscar\Anaconda3\lib\site-packages\IPython\lib\pretty.py", line 385, in pretty
    return self.type_pprinters[cls](obj, self, cycle)

  File "C:\Users\Oscar\sympy\sympy\interactive\printing.py", line 75, in _print_plain
    p.text(stringify_func(arg))

  File "C:\Users\Oscar\sympy\sympy\printing\pretty\pretty.py", line 2569, in pretty
    return pp.doprint(expr)

  File "C:\Users\Oscar\sympy\sympy\printing\pretty\pretty.py", line 65, in doprint
    return self._print(expr).render(**self._settings)

  File "C:\Users\Oscar\sympy\sympy\printing\printer.py", line 293, in _print
    return self.emptyPrinter(expr)

  File "C:\Users\Oscar\sympy\sympy\printing\pretty\pretty.py", line 55, in <lambda>
    self.emptyPrinter = lambda x: prettyForm(xstr(x))

  File "C:\Users\Oscar\sympy\sympy\printing\pretty\pretty_symbology.py", line 111, in xstr
    return unicode(*args)

  File "C:\Users\Oscar\sympy\sympy\core\basic.py", line 414, in __str__
    return sstr(self, order=None)

  File "C:\Users\Oscar\sympy\sympy\printing\str.py", line 888, in sstr
    s = p.doprint(expr)

  File "C:\Users\Oscar\sympy\sympy\printing\printer.py", line 249, in doprint
    return self._str(self._print(expr))

  File "C:\Users\Oscar\sympy\sympy\printing\printer.py", line 287, in _print
    return getattr(self, printmethod)(expr, **kwargs)

  File "C:\Users\Oscar\sympy\sympy\printing\str.py", line 220, in _print_LatticeOp
    args = sorted(expr.args, key=default_sort_key)

  File "C:\Users\Oscar\sympy\sympy\core\operations.py", line 460, in args
    return tuple(ordered(self._argset))

AttributeError: 'Min' object has no attribute '_argset'

In [24]: _.args
Traceback (most recent call last):

  File "<ipython-input-24-8e48ece508d1>", line 1, in <module>
    _.args

  File "C:\Users\Oscar\sympy\sympy\core\operations.py", line 460, in args
    return tuple(ordered(self._argset))

AttributeError: 'Min' object has no attribute '_argset'
```

Works for e.g. Add and Mul, but I cannot really figure out what the difference is since I can only find a single definition of the method. (Same error for Max, And, Or.)
