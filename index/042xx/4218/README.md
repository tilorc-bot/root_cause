# 4218: Implement global equations solver in sympy:

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4218](https://github.com/sympy/sympy/issues/4218) |
| **State** | open |
| **Labels** | `solvers`, `solvers.nsolve` |
| **Opened** | 2008-09-23 |
| **Updated** | 2020-03-06 |

## Body

Here is the algorithm that should work for all differentiable functions:

http://conference.scipy.org/proceedings/SciPy2008/paper_3/full_text.pdf

See also the issue #4213 for a real life nontrivial example.
