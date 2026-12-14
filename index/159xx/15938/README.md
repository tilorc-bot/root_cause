# 15938:  Function: srepr does not include assumptions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15938](https://github.com/sympy/sympy/issues/15938) |
| **State** | open |
| **Labels** | `assumptions`, `printing` |
| **Opened** | 2019-02-07 |
| **Updated** | 2019-02-08 |

## Body

Similar to PR #8819 which added support for assumptions in Symbol, the same ability would be really helpful for Function. If I understand #6494 correctly, Assumptions themselves should work for Function since https://github.com/sympy/sympy/commit/6b5a3977ae23d025d8b2e53029662a7fa800d21b.

Sadly, currently the following assertion fails:
```
x = Function('x', negative=0, integer=1)
assert eval(srepr(x)) == x
```

If I correctly understand the changes in #8819,  `_print_FunctionClass` in `printing/repr.py` has to extended to provide these information.

If someone could provide a little insight to the involved assumptions system I would happily try to add the missing lines.
