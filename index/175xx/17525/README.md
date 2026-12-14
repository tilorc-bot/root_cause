# 17525: Parsing `=` with inequalities causes `NameError`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17525](https://github.com/sympy/sympy/issues/17525) |
| **State** | open |
| **Labels** | `parsing` |
| **Opened** | 2019-08-27 |
| **Updated** | 2019-08-28 |

## Body

The following raises the error `NameError: name 'a' is not defined` (where we have followed the instructions of #9255 to parse equality comparisons).

```python
from sympy.parsing.sympy_parser import (parse_expr,
                                        standard_transformations,
                                        convert_equals_signs)

parse_expr("(a=b) | (a > 5)", transformations=standard_transformations + (convert_equals_signs,)) 
```

What's even stranger is that this also produces the same error
```python
parse_expr("(a=b)",transformations=standard_transformations + (convert_equals_signs,))
```
