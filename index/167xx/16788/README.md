# 16788: Add a argument option in isympy to append the certain path to sys.path

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16788](https://github.com/sympy/sympy/issues/16788) |
| **State** | open |
| **Labels** | `interactive` |
| **Opened** | 2019-05-08 |
| **Updated** | 2019-05-08 |

## Body

In order to make it more convenient to import custom module in isympy.

Is it possible to add command line option like `-p PATH`, or `-i PATH` to include a path (usually . - cwd) in sys.path. 

like that `isympy -i ./ -i ../`
