# 26732: ufuncify fails with NumPy 2.0 for specific symbol names

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26732](https://github.com/sympy/sympy/issues/26732) |
| **State** | open |
| **Labels** | `utilities.autowrap` |
| **Opened** | 2024-06-23 |
| **Updated** | 2024-06-23 |

## Body

This program:

```python
import sympy as sm
from sympy.utilities.autowrap import ufuncify
import numpy as np

I, J, K = sm.symbols('I, J, K')

f = ufuncify([I, J, K], I + J + K)

print(f(np.ones(10), np.ones(10), np.ones(10)))
```

fails to compile with NumPy 2.0 installed. I believe it has to do with `I` being declared in the new NumPy C headers.

With SymPy master and NumPy 1.26.4, the output is:

```bash
$ python test_I_in_ufuncify.py 
[3. 3. 3. 3. 3. 3. 3. 3. 3. 3.]
```

With SymPy master and NumPy 2.0, the output is:

```bash
$ python test_I_in_ufuncify.py 
Traceback (most recent call last):
  File "/home/moorepants/src/sympy/sympy/core/cache.py", line 72, in wrapper
    retval = cfunc(*args, **kwargs)
             ^^^^^^^^^^^^^^^^^^^^^^
TypeError: unhashable type: 'list'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/moorepants/src/sympy/sympy/utilities/autowrap.py", line 182, in _process_files
    retoutput = check_output(command, stderr=STDOUT)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/moorepants/miniconda/envs/numpy2/lib/python3.12/subprocess.py", line 466, in check_output
    return run(*popenargs, stdout=PIPE, timeout=timeout, check=True,
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/moorepants/miniconda/envs/numpy2/lib/python3.12/subprocess.py", line 571, in run
    raise CalledProcessError(retcode, process.args,
subprocess.CalledProcessError: Command '['/home/moorepants/miniconda/envs/numpy2/bin/python', 'setup.py', 'build_ext', '--inplace']' returned non-zero exit status 1.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/moorepants/src/sympy/test_I_in_ufuncify.py", line 7, in <module>
    f = ufuncify([I, J, K], I + J + K)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/moorepants/src/sympy/sympy/core/cache.py", line 76, in wrapper
    retval = func(*args, **kwargs)
             ^^^^^^^^^^^^^^^^^^^^^
  File "/home/moorepants/src/sympy/sympy/utilities/autowrap.py", line 1118, in ufuncify
    return code_wrapper.wrap_code(routines, helpers=helps)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/moorepants/src/sympy/sympy/utilities/autowrap.py", line 841, in wrap_code
    self._process_files(routines)
  File "/home/moorepants/src/sympy/sympy/utilities/autowrap.py", line 184, in _process_files
    raise CodeWrapError(
sympy.utilities.autowrap.CodeWrapError: Error while executing command: /home/moorepants/miniconda/envs/numpy2/bin/python setup.py build_ext --inplace. Command output is:
running build_ext
building 'wrapper_module_0' extension
creating build
creating build/temp.linux-x86_64-cpython-312
gcc -pthread -B /home/moorepants/miniconda/envs/numpy2/compiler_compat -fno-strict-overflow -DNDEBUG -O2 -Wall -fPIC -O2 -isystem /home/moorepants/miniconda/envs/numpy2/include -fPIC -O2 -isystem /home/moorepants/miniconda/envs/numpy2/include -fPIC -I/home/moorepants/miniconda/envs/numpy2/lib/python3.12/site-packages/numpy/_core/include -I/home/moorepants/miniconda/envs/numpy2/include/python3.12 -c wrapped_code_0.c -o build/temp.linux-x86_64-cpython-312/wrapped_code_0.o
gcc -pthread -B /home/moorepants/miniconda/envs/numpy2/compiler_compat -fno-strict-overflow -DNDEBUG -O2 -Wall -fPIC -O2 -isystem /home/moorepants/miniconda/envs/numpy2/include -fPIC -O2 -isystem /home/moorepants/miniconda/envs/numpy2/include -fPIC -I/home/moorepants/miniconda/envs/numpy2/lib/python3.12/site-packages/numpy/_core/include -I/home/moorepants/miniconda/envs/numpy2/include/python3.12 -c wrapper_module_0.c -o build/temp.linux-x86_64-cpython-312/wrapper_module_0.o
In file included from /home/moorepants/miniconda/envs/numpy2/lib/python3.12/site-packages/numpy/_core/include/numpy/ndarraytypes.h:1909,
                 from wrapper_module_0.c:3:
/home/moorepants/miniconda/envs/numpy2/lib/python3.12/site-packages/numpy/_core/include/numpy/npy_1_7_deprecated_api.h:17:2: warning: #warning "Using deprecated NumPy API, disable it with " "#define NPY_NO_DEPRECATED_API NPY_1_7_API_VERSION" [-Wcpp]
   17 | #warning "Using deprecated NumPy API, disable it with " \
      |  ^~~~~~~
In file included from /home/moorepants/miniconda/envs/numpy2/lib/python3.12/site-packages/numpy/_core/include/numpy/npy_common.h:376,
                 from /home/moorepants/miniconda/envs/numpy2/lib/python3.12/site-packages/numpy/_core/include/numpy/ndarraytypes.h:4:
wrapped_code_0.h:3:25: error: expected ‘)’ before ‘__extension__’
    3 | double autofunc0(double I, double J, double K);
      |                         ^
In file included from wrapper_module_0.c:6:
wrapped_code_0.h:3:28: error: expected ‘;’, ‘,’ or ‘)’ before ‘double’
    3 | double autofunc0(double I, double J, double K);
      |                            ^~~~~~
wrapper_module_0.c: In function ‘wrapped_255171613548352_ufunc’:
wrapper_module_0.c:29:29: warning: implicit declaration of function ‘autofunc0’ [-Wimplicit-function-declaration]
   29 |         *((double *)out0) = autofunc0(*(double *)in0, *(double *)in1, *(double *)in2);
      |                             ^~~~~~~~~
error: command '/usr/bin/gcc' failed with exit code 1
```
