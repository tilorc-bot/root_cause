# 28504: Make sympy.utilities._compilation fully functional and public

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28504](https://github.com/sympy/sympy/issues/28504) |
| **State** | open |
| **Labels** | `utilities` |
| **Opened** | 2025-10-26 |
| **Updated** | 2025-10-26 |

## Body

sympy.utilities._compilation is similar to this package: https://github.com/bjodah/pycompilation and is included in sympy (as a second version of pycompilation) to support on-the-fly compilation of generated C, C++, and Fortran code. It was never fully completed but offers nice functionality for users and downstream libraries. We should get it into functional shape, make it public, and also have the autowrap tooling use it (if it doesn't already). The package likely does not work on mac and windows yet so that needs to be addressed. Having CI on those OS's to test the functionality would be ideal.
