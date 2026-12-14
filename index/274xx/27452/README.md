# 27452: Include datetime in code generation header

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27452](https://github.com/sympy/sympy/issues/27452) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-01-07 |
| **Updated** | 2025-01-08 |

## Body

The title says it all. The code generation header [here](https://github.com/sympy/sympy/blob/d7938cbc2f703801413075c147f54db350d29bff/sympy/utilities/codegen.py#L855) does not contain any datetime stamping.

Could something simple like the following be added to the header?
```
import datetime
datetime.datetime.now()
```

I am reporting this as an issue because I am not setup for contributing to SymPy at the moment and maybe someone else could apply this quickly.
