# 23168: Parsing: shift with symbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23168](https://github.com/sympy/sympy/issues/23168) |
| **State** | open |
| **Labels** | `core`, `parsing` |
| **Opened** | 2022-02-26 |
| **Updated** | 2022-02-26 |

## Body

When trying to parse an expression `parse_expr('1 << qwer')` I get an exception:

```
ValueError: Error from parse_expr with transformed code: "Integer (1 )<<Symbol ('qwer' )"

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "c:\projects\sympy\venv\lib\site-packages\sympy\parsing\sympy_parser.py", line 1026, in parse_expr       
    raise e from ValueError(f"Error from parse_expr with transformed code: {code!r}")
  File "c:\projects\sympy\venv\lib\site-packages\sympy\parsing\sympy_parser.py", line 1017, in parse_expr       
    rv = eval_expr(code, local_dict, global_dict)
  File "c:\projects\sympy\venv\lib\site-packages\sympy\parsing\sympy_parser.py", line 912, in eval_expr
    code, global_dict, local_dict)  # take local objects in preference
  File "<string>", line 1, in <module>
TypeError: unsupported operand type(s) for <<: 'One' and 'Symbol'
```

Are there any plans to support it? Is there a workaround?
