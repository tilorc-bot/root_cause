# 15796: `sympy.log` fails with ValueError when base is given as keyword argument

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15796](https://github.com/sympy/sympy/issues/15796) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2019-01-17 |
| **Updated** | 2020-05-27 |

## Body

```import sympy

sympy.log(10, base=10)
```
```
ValueError                                Traceback (most recent call last)
<ipython-input-8-a069a4bd40cb> in <module>
----> 1 sympy.log(10, base=10)

~/.local/anaconda3/lib/python3.7/site-packages/sympy/core/function.py in __new__(cls, *args, **options)
    440 
    441         evaluate = options.get('evaluate', global_evaluate[0])
--> 442         result = super(Function, cls).__new__(cls, *args, **options)
    443         if evaluate and isinstance(result, cls) and result.args:
    444             pr2 = min(cls._should_evalf(a) for a in result.args)

~/.local/anaconda3/lib/python3.7/site-packages/sympy/core/function.py in __new__(cls, *args, **options)
    246 
    247         if options:
--> 248             raise ValueError("Unknown options: %s" % options)
    249 
    250         if evaluate:

ValueError: Unknown options: {'base': 10}
```
