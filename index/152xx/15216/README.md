# 15216: Codegen unsupported functions: raise errors or insert comments?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15216](https://github.com/sympy/sympy/issues/15216) |
| **State** | open |
| **Labels** | `codegen` |
| **Opened** | 2018-09-11 |
| **Updated** | 2018-09-11 |

## Body

@asmeurer sez:
> [W]ith the C and Fortran printers, because they just printed a comment. The
> Octave printer produces an error. I never understood why we used comments
> instead of errors.

Follow up on this; is it so?  If its different from `ccode` and `fcode`, fix it.
