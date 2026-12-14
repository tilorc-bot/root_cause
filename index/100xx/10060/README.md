# 10060: Codegen doesn't support 1-D arrays for Fortran

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10060](https://github.com/sympy/sympy/issues/10060) |
| **State** | open |
| **Labels** | `utilities.codegen` |
| **Opened** | 2015-10-28 |
| **Updated** | 2015-10-28 |

## Body

See https://stackoverflow.com/questions/33355858/sympy-generate-fortran-code-with-one-dimensional-array. If you give codegen a 3x1 Matrix, it generates code for a 3x1 array. 

This behavior is probably correct, but there ought to be a way to generate code for a one-dimensional (or even n-dimensional really) array. The main question here is, what SymPy object would be correct to use? @Upabjojr 

Interestingly, codegen does support `Tuple`, but only for octave (C and Fortran give an error that they only support single or no return value). 

