# 3447: User-defined assumptions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#3447](https://github.com/sympy/sympy/issues/3447) |
| **State** | open |
| **Labels** | `Bug`, `assumptions`, `imported` |
| **Opened** | 2007-09-10 |
| **Updated** | 2021-11-19 |

## Body

bc.. ondra@fuji:~/sympy$ bin/isympy 
Python console for SymPy.

In [1]: x = Symbol("x", positive=True)

In [2]: x = Symbol("x", blbost=True)

the [2] should raise an exception

p. Original issue for "#3447":https://github.com/sympy/sympy/issues/3447: "http://code.google.com/p/sympy/issues/detail?id=348":http://code.google.com/p/sympy/issues/detail?id=348

p. Original author: "https://code.google.com/u/104039945248245758823/":https://code.google.com/u/104039945248245758823/

