# 16918: [Discussion] Issues related to Float

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16918](https://github.com/sympy/sympy/issues/16918) |
| **State** | open |
| **Labels** | `Needs Decision`, `floats` |
| **Opened** | 2019-05-29 |
| **Updated** | 2019-10-10 |

## Body

<!-- The title above should be a short description of the issue. -->

#### Topics of discussion

1. How should precision affect the result?
2. Should Floats like `1.0` be treated as integers? Technically, is `Float(1.0).is_integer == True` a valid consideration?

#### Other comments/references
[1] https://github.com/sympy/sympy/pull/16897
[2] https://github.com/sympy/sympy/pull/16916
There are many comments over other issues but since, they are distributed, definite conclusions are not reached on the above topics.
ping @smichr @jksuom @oscarbenjamin 
