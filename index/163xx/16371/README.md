# 16371: Autowrap test failing

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16371](https://github.com/sympy/sympy/issues/16371) |
| **State** | open |
| **Labels** | `utilities.autowrap` |
| **Opened** | 2019-03-21 |
| **Updated** | 2019-03-21 |

## Body

Log from @anubhav4sachan in gitter

```
(base) anubhav@anubhav-VirtualBox:~/github/sympy$ ./bin/test sympy/external/tests/test_autowrap.py
============================= test process starts ==============================
executable: /home/anubhav/anaconda3/bin/python (3.7.1-final-0) [CPython]
architecture: 64-bit
cache: yes
ground types: gmpy 2.0.8
numpy: 1.15.4
random seed: 65655941
hash randomization: on (PYTHONHASHSEED=2084832906)

sympy/external/tests/test_autowrap.py[16] sssssssEEEEEEEEE [FAIL]

__ sympy/external/tests/test_autowrap.py:test_autowrap_custom_printer __
Traceback (most recent call last):
File "/home/anubhav/github/sympy/sympy/utilities/autowrap.py", line 168, in _process_files
retoutput = check_output(command, stderr=STDOUT)
File "/home/anubhav/anaconda3/lib/python3.7/subprocess.py", line 389, in check_output
**kwargs).stdout
File "/home/anubhav/anaconda3/lib/python3.7/subprocess.py", line 481, in run
output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['/home/anubhav/anaconda3/bin/python', 'setup.py', 'build_ext', '--inplace']' returned non-zero exit status 1.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
File "/home/anubhav/github/sympy/sympy/external/tests/test_autowrap.py", line 289, in test_autowrap_custom_printer
func = autowrap(expr, backend='cython', tempdir=tmpdir, code_gen=gen)
File "/home/anubhav/github/sympy/sympy/utilities/autowrap.py", line 643, in autowrap
return code_wrapper.wrap_code(routine, helpers=helps)
File "/home/anubhav/github/sympy/sympy/utilities/autowrap.py", line 149, in wrap_code
self._process_files(routine)
File "/home/anubhav/github/sympy/sympy/utilities/autowrap.py", line 172, in _process_files
" ".join(command), e.output.decode('utf-8')))
sympy.utilities.autowrap.CodeWrapError: Error while executing command: /home/anubhav/anaconda3/bin/python setup.py build_ext --inplace. Command output is:
Compiling wrapper_module_9.pyx because it changed.
[1/1] Cythonizing wrapper_module_9.pyx
running build_ext
building 'wrapper_module_9' extension
creating build
creating build/temp.linux-x86_64-3.7
gcc -pthread -B /home/anubhav/anaconda3/compiler_compat -Wl,--sysroot=/ -Wsign-compare -DNDEBUG -g -fwrapv -O3 -Wall -Wstrict-prototypes -fPIC -I/home/anubhav/anaconda3/include/python3.7m -c wrapper_module_9.c -o build/temp.linux-x86_64-3.7/wrapper_module_9.o -std=c99
/home/anubhav/anaconda3/lib/python3.7/site-packages/Cython/Compiler/Main.py:367: FutureWarning: Cython directive 'language_level' not set, using 2 for now (Py2). This will change in a later release! File: /tmp/tmp7kyn_oow/wrapper_module_9.pyx
tree = Parsing.p_module(s, pxd, full_module_name)
error: command 'gcc' failed with exit status 1
```
