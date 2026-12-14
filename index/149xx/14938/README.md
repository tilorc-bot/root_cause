# 14938: ufunctify ImportError: Symbol not found: _re

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14938](https://github.com/sympy/sympy/issues/14938) |
| **State** | open |
| **Labels** | `utilities.autowrap` |
| **Opened** | 2018-07-17 |
| **Updated** | 2019-02-09 |

## Body

when executing
```python
import sympy
from sympy.utilities.autowrap import ufuncify

x1 = sympy.symbols("x1")
expr = sympy.re(x1)
f = ufuncify(x1, expr)
```
I get the following error:
```
---------------------------------------------------------------------------
ImportError                               Traceback (most recent call last)
~/Desktop/sympy_error.py in <module>()
      7 x1 = sympy.symbols("x1")
      8 expr = sympy.re(x1)
----> 9 f = ufuncify(x1, expr)

~/anaconda/envs/python36/lib/python3.6/site-packages/sympy/utilities/autowrap.py in ufuncify(args, expr, language, backend, tempdir, flags, verbose, helpers, **kwargs)
   1080         routines = [make_routine('autofunc{}'.format(idx), exprx, args) for
   1081                     idx, exprx in enumerate(expr)]
-> 1082         return code_wrapper.wrap_code(routines, helpers=helps)
   1083     else:
   1084         # Dummies are used for all added expressions to prevent name clashes

~/anaconda/envs/python36/lib/python3.6/site-packages/sympy/utilities/autowrap.py in wrap_code(self, routines, helpers)
    809             self._prepare_files(routines, funcname)
    810             self._process_files(routines)
--> 811             mod = __import__(self.module_name)
    812         finally:
    813             sys.path.remove(workdir)

ImportError: dlopen(/private/var/folders/9v/77gy7pfd2_bdcpy3vp6nzkz80000gn/T/tmp1r4f5o4__sympy_compile/wrapper_module_1.cpython-36m-darwin.so, 2): Symbol not found: _re
  Referenced from: /private/var/folders/9v/77gy7pfd2_bdcpy3vp6nzkz80000gn/T/tmp1r4f5o4__sympy_compile/wrapper_module_1.cpython-36m-darwin.so
  Expected in: flat namespace
 in /private/var/folders/9v/77gy7pfd2_bdcpy3vp6nzkz80000gn/T/tmp1r4f5o4__sympy_compile/wrapper_module_1.cpython-36m-darwin.so
```
versions: 
macOS 10.13.5 (17F77)
Python 3.6 (installed via anaconda)
sympy 1.1.1

on Linux the error is similar, only at the end it reads
`ImportError: /tmp/tmpcf_uct2h_sympy_compile/wrapper_module_0.cpython-36m-x86_64-linux-gnu.so: undefined symbol: re`
