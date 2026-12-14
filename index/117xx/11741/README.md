# 11741: SymPy not working with Jython

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11741](https://github.com/sympy/sympy/issues/11741) |
| **State** | open |
| **Labels** | `Alternate Python` |
| **Opened** | 2016-10-17 |
| **Updated** | 2022-09-22 |

## Body

There are several issues with it:
- Using setup.py install, sympy throws "Method code too large!"
  Excluding the .py files causing that fixed this, since I don't think it was necessary for my use. Those .py files are: sympy\polyquinticconst.py, sympy\polys\bench_solvers.py, sympy\physics\quantum\test_spin.py
  Afterwards, it tries to install mpmath, which also throws an error (can't remember the exact error, something about memory/heap being exceeded, I think)
  Afterwards, I installed mpmath before installing sympy, but mpmath also throws the same error (but that's beside the point).
- Trying to import sympy gives the following error:
  File "C:\jython2.7.0\Lib\site-packages\sympy-1.0-py2.7.egg\sympy__init__.py",
  line 46, in <module>
    from .core import *
  ImportError: No module named core

I really need to use sympy with Jython for the concurrent module, so any help would be really appreciated.

