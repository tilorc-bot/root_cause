# 14727: secondquant.py FockStateFermionKet __str__() crash

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14727](https://github.com/sympy/sympy/issues/14727) |
| **State** | open |
| **Labels** | `physics.quantum` |
| **Opened** | 2018-05-19 |
| **Updated** | 2023-04-15 |

## Body

The following code snippet causes a crash, which I discovered because my print()-statements were giving me crashes. For some reason `state.__repr__()` is fine. Also, `state` turns out to be a `FockStateKet((0,))` instead of a `FockStateFermionKet((0,))` as I would have expected. It also crashes on http://live.sympy.org/. I have provided an error traceback below. Am I doing things wrong?

Edit after 15 minutes: I found this pull-request where there was a lot of discussion about the Fermion code in secondquant.py, might be related. https://github.com/sympy/sympy/pull/942

```
import sympy.physics.secondquant as sq
import sympy as sp # version 1.1.1

state = sq.FKet([sp.Symbol('0')]) # a Fermionic ket
    # for some reason this is a FockStateKet((0,)) instead of FockStateFermionKet((0,))
state.__str__() # crash
    # for some reason, __repr__ is fine

r"""
Error traceback

 File "C:/Users/spmvg/Documents/strange_crash.py", line 5, in <module>
    state.__str__() # crash

  File "C:\Users\spmvg\AppData\Local\Continuum\Anaconda3\lib\site-packages\sympy\physics\secondquant.py", line 931, in __str__
    return "%s%r%s" % (self.lbracket, self._labels(), self.rbracket)

  File "C:\Users\spmvg\AppData\Local\Continuum\Anaconda3\lib\site-packages\sympy\physics\secondquant.py", line 1173, in _labels
    return self._negate_holes(self.args[0])

  File "C:\Users\spmvg\AppData\Local\Continuum\Anaconda3\lib\site-packages\sympy\physics\secondquant.py", line 1164, in _negate_holes
    return tuple([-i if i <= self.fermi_level else i for i in list])

  File "C:\Users\spmvg\AppData\Local\Continuum\Anaconda3\lib\site-packages\sympy\physics\secondquant.py", line 1164, in <listcomp>
    return tuple([-i if i <= self.fermi_level else i for i in list])

  File "C:\Users\spmvg\AppData\Local\Continuum\Anaconda3\lib\site-packages\sympy\core\relational.py", line 195, in __nonzero__
    raise TypeError("cannot determine truth value of Relational")

TypeError: cannot determine truth value of Relational
"""
```
