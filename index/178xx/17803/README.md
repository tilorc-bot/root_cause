# 17803: Add a guard against people using * in LaTeX in the docs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17803](https://github.com/sympy/sympy/issues/17803) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2019-10-25 |
| **Updated** | 2019-10-26 |

## Body

If a LaTeX expression in the docs contains `*`, it is almost certainly wrong, meaning the person is writing the LaTeX as SymPy/Python code instead of proper LaTeX. It doesn't help that single backticks currently produce math in the docs (https://github.com/sympy/sympy/issues/13519). 

We should make the docs build fail if `*` is contained in a LaTeX expression. This will probably require using the Sphinx extension API.  For the very rare cases where a `*` is actually desired, we can allow `{*}` to pass without an error.

CC @sympy/gsod 
