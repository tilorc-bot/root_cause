# 27497: pip and conda packages, their names and metadata

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27497](https://github.com/sympy/sympy/issues/27497) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-01-21 |
| **Updated** | 2025-01-21 |

## Body

Hi *,
I'm dealing a lot with conda/pip package management in my organization.
Recently I stumbled across this finding: sympy seems to written in pure python, no C/Go/Rust/... code included or linked to.
Therefore the pip wheels are named 'sympy-...-any.whl' and the conda packages reside below 'noarch'.
Nevertheless there are packages on conda-forge available with buildstrings that begin with 'pypy', AFAIK indicating that those packages are to be used with PyPy instead of CPython.
First question: Why are those packages present at all, additionally to the usual packages with buildstrings of the form 'pyxxxxx'?
Furthermore: In the metadata of these pypy-packages there's the dependency 'python * *_cpython' given, indicating that those packages are to be used with CPython only.
Second question: Isn't this a contradiction to the package's name?
Can anybody shed some light on this issue?
Thanks in advance!
