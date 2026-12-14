# 9651: autowrap tests fail on Windows with VisualStudio

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9651](https://github.com/sympy/sympy/issues/9651) |
| **State** | open |
| **Labels** | `Windows` |
| **Opened** | 2015-07-11 |
| **Updated** | 2015-07-11 |

## Body

```
___________________________________________________________________________
______ sympy\external\tests\test_autowrap.py:test_ufuncify_C_Cython _______
  File "c:\users\aaron meurer\documents\github\sympy\sympy\external\tests\test_a
utowrap.py", line 158, in test_ufuncify_C_Cython
    runtest_ufuncify('C', 'cython')
  File "c:\users\aaron meurer\documents\github\sympy\sympy\external\tests\test_a
utowrap.py", line 93, in runtest_ufuncify
    fabc = ufuncify([a, b, c], a*b + c, backend=backend)
  File ".\sympy\core\cache.py", line 95, in wrapper
    retval = func(*args, **kwargs)
  File ".\sympy\utilities\autowrap.py", line 896, in ufuncify
    tempdir, args, flags, verbose, helpers)
  File ".\sympy\core\cache.py", line 95, in wrapper
    retval = func(*args, **kwargs)
  File ".\sympy\utilities\autowrap.py", line 525, in autowrap
    return code_wrapper.wrap_code(routine, helpers=helps)
  File ".\sympy\utilities\autowrap.py", line 144, in wrap_code
    self._process_files(routine)
  File ".\sympy\utilities\autowrap.py", line 167, in _process_files
    " ".join(command), e.output.decode()))
sympy.utilities.autowrap.CodeWrapError: Error while executing command: C:\Users\
Aaron Meurer\Miniconda3\python.exe setup.py build_ext --inplace. Command output
is:
running build_ext
cythoning wrapper_module_6.pyx to wrapper_module_6.c
building 'wrapper_module_6' extension
creating build
creating build\temp.win-amd64-3.3
creating build\temp.win-amd64-3.3\Release
C:\Program Files (x86)\Microsoft Visual Studio 10.0\VC\BIN\amd64\cl.exe /c /nolo
go /Ox /MD /W3 /GS- /DNDEBUG "-IC:\Users\Aaron Meurer\Miniconda3\lib\site-packag
es\numpy\core\include" "-IC:\Users\Aaron Meurer\Miniconda3\include" "-IC:\Users\
Aaron Meurer\Miniconda3\include" /Tcwrapper_module_6.c /Fobuild\temp.win-amd64-3
.3\Release\wrapper_module_6.obj -std=c99
cl : Command line warning D9002 : ignoring unknown option '-std=c99'
wrapper_module_6.c
c:\users\aaron meurer\miniconda3\lib\site-packages\numpy\core\include\numpy\npy_
1_7_deprecated_api.h(12) : Warning Msg: Using deprecated NumPy API, disable it b
y #defining NPY_NO_DEPRECATED_API NPY_1_7_API_VERSION
wrapper_module_6.c(1326) : warning C4244: '=' : conversion from 'npy_intp' to 'i
nt', possible loss of data
C:\Program Files (x86)\Microsoft Visual Studio 10.0\VC\BIN\amd64\cl.exe /c /nolo
go /Ox /MD /W3 /GS- /DNDEBUG "-IC:\Users\Aaron Meurer\Miniconda3\lib\site-packag
es\numpy\core\include" "-IC:\Users\Aaron Meurer\Miniconda3\include" "-IC:\Users\
Aaron Meurer\Miniconda3\include" /Tcwrapped_code_6.c /Fobuild\temp.win-amd64-3.3
\Release\wrapped_code_6.obj -std=c99
cl : Command line warning D9002 : ignoring unknown option '-std=c99'
wrapped_code_6.c
wrapped_code_6.c(4) : error C2143: syntax error : missing ';' before 'type'
wrapped_code_6.c(4) : error C2143: syntax error : missing ';' before 'type'
wrapped_code_6.c(4) : error C2143: syntax error : missing ')' before 'type'
wrapped_code_6.c(4) : error C2143: syntax error : missing ';' before 'type'
wrapped_code_6.c(4) : error C2065: 'Dummy_16_17' : undeclared identifier
wrapped_code_6.c(4) : warning C4552: '<' : operator has no effect; expected oper
ator with side-effect
wrapped_code_6.c(4) : error C2065: 'Dummy_16_17' : undeclared identifier
wrapped_code_6.c(4) : error C2059: syntax error : ')'
wrapped_code_6.c(4) : error C2143: syntax error : missing ';' before '{'
wrapped_code_6.c(5) : error C2065: 'Dummy_16_17' : undeclared identifier
wrapped_code_6.c(5) : error C2065: 'Dummy_16_17' : undeclared identifier
wrapped_code_6.c(5) : error C2065: 'Dummy_16_17' : undeclared identifier
wrapped_code_6.c(5) : error C2065: 'Dummy_16_17' : undeclared identifier
error: command '"C:\Program Files (x86)\Microsoft Visual Studio 10.0\VC\BIN\amd6
4\cl.exe"' failed with exit status 2


== tests finished: 10 passed, 5 skipped, 4 exceptions, in 20.10 seconds ===
DO *NOT* COMMIT!

C:\Users\Aaron Meurer\Documents\GitHub\sympy>
```

