# 21150: Deprecate Theano printer

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21150](https://github.com/sympy/sympy/issues/21150) |
| **State** | open |
| **Labels** | `Deprecation Removal`, `printing` |
| **Opened** | 2021-03-22 |
| **Updated** | 2025-04-15 |

## Body

Theano development officially ended and the project has been succeeded by a fork named [Aesara](https://github.com/pymc-devs/aesara).  The [README](https://github.com/Theano/Theano/blob/8e9611715b33672d4b65b3fe232988c4adac970a/README.rst) in the official Theano repository confirms this.

This issue proposes the deprecation and removal of the Theano printer code in SymPy.

New Aesara printing code will take the place of the deprecated Theano code, so that once a user has updated their Theano code to work with Aesara, the SymPy Aesara printer can be used in exactly the same way as the old Theano printer.  The only change involved is a simple name change from `theano` to `aesara` (e.g. `AesaraPrinter`, `aesara_code`, `aesara_function` in `sympy.printing.aesaracode`).

Once the new Aesara printing code has been merged and the deprecation period is over, the files `sympy.printing.theanocode` and `sympy.printing.tests.test_aesaracode` can be removed.

N.B.: There is a related discussion [here](https://groups.google.com/g/sympy/c/Z6WWUuVFH6c/).
