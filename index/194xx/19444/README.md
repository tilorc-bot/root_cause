# 19444: init_printing only enables plaintext printing if the object supports latex printing

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19444](https://github.com/sympy/sympy/issues/19444) |
| **State** | open |
| **Labels** | `interactive` |
| **Opened** | 2020-05-27 |
| **Updated** | 2020-05-28 |

## Body

The use of `_can_print_latex` in this function looks like accidental nonsense to me:

https://github.com/sympy/sympy/blob/6de346061821d2bc5b7e11be0382baaf2b22083d/sympy/interactive/printing.py#L86-L91

The presence of support for latex printing shouldn't affect whether pretty printing is used, should it?
