# 11487: Windows executable should run with elevated (administrator) permissions at start

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11487](https://github.com/sympy/sympy/issues/11487) |
| **State** | open |
| **Labels** | `Uncategorised` |
| **Opened** | 2016-08-08 |
| **Updated** | 2019-03-13 |

## Body

Even if my Python is in a directory where writing doesn't need administrator privilege. The `sympy-1.0.win32.exe` executable fails to properly install sympy as it also tries to create some `keys`!  

I have tried and `import sympy` doesn't work if the "key creation" fails! I had to `run as administrator` for this to work. Since other setups (for games and other softwares) run as administrator automatically, I guess sympy executable should do this too...

