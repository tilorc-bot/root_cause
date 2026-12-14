# 17125: Error in automatic construction of symbols when enable doctest as well

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17125](https://github.com/sympy/sympy/issues/17125) |
| **State** | open |
| **Labels** | `interactive` |
| **Opened** | 2019-06-29 |
| **Updated** | 2019-06-30 |

## Body

# Version:
sympy - 1.4
ipython - 7.5.0

# Reproduce

```bash
$ isympy -aid 
Traceback (most recent call last):
  File "/usr/bin/isympy", line 11, in <module>
    load_entry_point('sympy==1.4', 'console_scripts', 'isympy')()
  File "/usr/lib/python3.7/site-packages/isympy.py", line 339, in main
    init_session(ipython, **args)
  File "/usr/lib/python3.7/site-packages/sympy/interactive/session.py", line 443, in init_session
    raise RuntimeError("automatic construction of symbols is possible only in IPython 0.11 or above")
RuntimeError: automatic construction of symbols is possible only in IPython 0.11 or above

$ isympy -ad
Traceback (most recent call last):
  File "/usr/bin/isympy", line 11, in <module>
    load_entry_point('sympy==1.4', 'console_scripts', 'isympy')()
  File "/usr/lib/python3.7/site-packages/isympy.py", line 339, in main
    init_session(ipython, **args)
  File "/usr/lib/python3.7/site-packages/sympy/interactive/session.py", line 443, in init_session
    raise RuntimeError("automatic construction of symbols is possible only in IPython 0.11 or above")
RuntimeError: automatic construction of symbols is possible only in IPython 0.11 or above


isympy -id
Traceback (most recent call last):
  File "/usr/bin/isympy", line 11, in <module>
    load_entry_point('sympy==1.4', 'console_scripts', 'isympy')()
  File "/usr/lib/python3.7/site-packages/isympy.py", line 339, in main
    init_session(ipython, **args)
  File "/usr/lib/python3.7/site-packages/sympy/interactive/session.py", line 445, in init_session
    raise RuntimeError("automatic int to Integer transformation is possible only in IPython 0.11 or above")
RuntimeError: automatic int to Integer transformation is possible only in IPython 0.11 or above

```

But when run isympy as `isympy -ai`, it works fine. 

