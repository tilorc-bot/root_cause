# 15359: Only install isympy with setuptools on Windows

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15359](https://github.com/sympy/sympy/issues/15359) |
| **State** | open |
| **Labels** | `IPython` |
| **Opened** | 2018-10-08 |
| **Updated** | 2019-01-30 |

## Body

In https://github.com/sympy/sympy/pull/13193 we install isympy with setuptools if setuptools is installed, so that it can work on Windows. But we should perhaps be more conservative and only do so on Windows, so that we don't runtime depend on pkg_resources (c.f. https://github.com/conda-forge/sympy-feedstock/pull/13#discussion_r223233385). 
