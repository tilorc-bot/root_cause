# 12650: No permutedims(,) in sympy.tensor.array.arrayop.py

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12650](https://github.com/sympy/sympy/issues/12650) |
| **State** | open |
| **Labels** | `external` |
| **Opened** | 2017-05-17 |
| **Updated** | 2019-03-08 |

## Body

Hello,
I fail to import permutedims(,) from sympy.tensor.array in a jupyter-notebook under conda 4.3.18 on osx-64. I looked in the arrayop.py itself and there is no such function there. I have updated sympy through conda, but the problem persists (sympy is v1.0.1 according to conda). I also tried to update it manually through 'conda install sympy=1.0.1', but it says that there is no such package in current osx-64 channels. 
Thank you in advance for any hint!
