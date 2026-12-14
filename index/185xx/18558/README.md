# 18558: Add a percent (%) transformer to the optional transformers in sympy_parser.py

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18558](https://github.com/sympy/sympy/issues/18558) |
| **State** | open |
| **Labels** | `parsing` |
| **Opened** | 2020-02-03 |
| **Updated** | 2023-04-13 |

## Body

In spreadsheets such as an Excel / Google Docs spreadsheet, I can calculate the percentage of a number using a percent sign.

Example: Google Spreadsheet for equation  =500*10% give me answer 50.

I want to parse a similar expression with parse_expr, but I get an error
```
>> parse_expr('500*10%')
Traceback (most recent call last):
  File "<console>", line 1, in <module>
  File "/path_to_python_libs//lib/python3.8/site-packages/sympy/parsing/sympy_parser.py", line 1008, in parse_expr
    return eval_expr(code, local_dict, global_dict)
  File "/path_to_python_libs/ib/python3.8/site-packages/sympy/parsing/sympy_parser.py", line 902, in eval_expr
    expr = eval(
  File "<string>", line 1
    Integer (500 )*Integer (10 )%
                                ^
SyntaxError: unexpected EOF while parsing
```

maybe there are simple tricks to enable or implement in SimPy processing the percent sign?
or only way is need implement my custom transformation?

thanks
