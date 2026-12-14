# 15156: import_module should return false if an exception occurs other than importError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15156](https://github.com/sympy/sympy/issues/15156) |
| **State** | open |
| **Labels** | `external` |
| **Opened** | 2018-08-27 |
| **Updated** | 2018-09-29 |

## Body

I have some code that imports theano. A bare exception is raised in the import of theano. SymPy's `import_module()` propagated the error instead catching it and returning `False`. Not quite sure why, but ideally this Exception would be caught. A traceback:

```
## -- End pasted text --

You can find the C code in this temporary file: /tmp/theano_compilation_error_lc0x3bkf
library gcc_s is not found.
---------------------------------------------------------------------------
ImportError                               Traceback (most recent call last)
~/miniconda3/lib/python3.5/site-packages/theano/gof/lazylinker_c.py in <module>()
     80                     version,
---> 81                     actual_version, force_compile, _need_reload))
     82 except ImportError:

ImportError: Version check of the existing lazylinker compiled file. Looking for version 0.211, but found 0.21. Extra debug information: force_compile=False, _need_reload=True

During handling of the above exception, another exception occurred:

ImportError                               Traceback (most recent call last)
~/miniconda3/lib/python3.5/site-packages/theano/gof/lazylinker_c.py in <module>()
    104                         version,
--> 105                         actual_version, force_compile, _need_reload))
    106         except ImportError:

ImportError: Version check of the existing lazylinker compiled file. Looking for version 0.211, but found 0.21. Extra debug information: force_compile=False, _need_reload=True

During handling of the above exception, another exception occurred:

Exception                                 Traceback (most recent call last)
<ipython-input-2-958b2d3b74e3> in <module>()
      1 from numpy import array, linspace, sin
----> 2 from pydy.system import System
      3 
      4 sys = System(kane,
      5              constants={mass: 1.0, stiffness: 1.0,

~/src/pydy/pydy/system.py in <module>()
     60 from scipy.integrate import odeint
     61 
---> 62 from .codegen.ode_function_generators import generate_ode_function
     63 from .utils import PyDyFutureWarning
     64 

~/src/pydy/pydy/codegen/ode_function_generators.py in <module>()
     15 from sympy.core.function import UndefinedFunction, Derivative
     16 Cython = sm.external.import_module('Cython')
---> 17 theano = sm.external.import_module('theano')
     18 if theano:
     19     from sympy.printing.theanocode import theano_function

~/miniconda3/lib/python3.5/site-packages/sympy/external/importtools.py in import_module(module, min_module_version, min_python_version, warn_not_installed, warn_old_version, module_version_attr, module_version_attr_call_args, __import__kwargs, catch)
    131 
    132     try:
--> 133         mod = __import__(module, **__import__kwargs)
    134 
    135         ## there's something funny about imports with matplotlib and py3k. doing

~/miniconda3/lib/python3.5/site-packages/theano/__init__.py in <module>()
    108     object2, utils)
    109 
--> 110 from theano.compile import (
    111     SymbolicInput, In,
    112     SymbolicOutput, Out,

~/miniconda3/lib/python3.5/site-packages/theano/compile/__init__.py in <module>()
     10 from theano.compile.function_module import *
     11 
---> 12 from theano.compile.mode import *
     13 
     14 from theano.compile.io import *

~/miniconda3/lib/python3.5/site-packages/theano/compile/mode.py in <module>()
      9 import theano
     10 from theano import gof
---> 11 import theano.gof.vm
     12 from theano import config
     13 from six import string_types

~/miniconda3/lib/python3.5/site-packages/theano/gof/vm.py in <module>()
    672     if not theano.config.cxx:
    673         raise theano.gof.cmodule.MissingGXX('lazylinker will not be imported if theano.config.cxx is not set.')
--> 674     from . import lazylinker_c
    675 
    676     class CVM(lazylinker_c.CLazyLinker, VM):

~/miniconda3/lib/python3.5/site-packages/theano/gof/lazylinker_c.py in <module>()
    138             args = cmodule.GCC_compiler.compile_args()
    139             cmodule.GCC_compiler.compile_str(dirname, code, location=loc,
--> 140                                              preargs=args)
    141             # Save version into the __init__.py file.
    142             init_py = os.path.join(loc, '__init__.py')

~/miniconda3/lib/python3.5/site-packages/theano/gof/cmodule.py in compile_str(module_name, src_code, location, include_dirs, lib_dirs, libs, preargs, py_module, hide_symbols)
   2386             # difficult to read.
   2387             raise Exception('Compilation failed (return status=%s): %s' %
-> 2388                             (status, compile_stderr.replace('\n', '. ')))
   2389         elif config.cmodule.compilation_warning and compile_stderr:
   2390             # Print errors just below the command line.

Exception: Compilation failed (return status=1): /usr/bin/ld: cannot find -lgcc_s. collect2: error: ld returned 1 exit status. 
```
