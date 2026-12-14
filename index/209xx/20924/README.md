# 20924: Possible bug in as_coeff_add()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20924](https://github.com/sympy/sympy/issues/20924) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-02-08 |
| **Updated** | 2021-02-10 |

## Body

```
>>> sympy.__version__
'1.7.1'
>>> a = 2*x + 3.1
>>> a.as_coeff_add()
(0, (3.10000000000000, 2*x))
>>> b = 2*x + 3
>>> b.as_coeff_add()
(3, (2*x,))
>>> print(isinstance(a,Add))
True
>>> print(isinstance(b,Add))
True
```
I am not sure if this is a bug. I was working on a method and wanted to 'extract ' the terms out of a expression, which i knew was an instance of class Add.
[this doc page ](https://docs.sympy.org/latest/modules/core.html) that  the resut of this is of the form (c,args) where c is rational, and 3.1 is also rational, then why is it not returned as the first argument? 

