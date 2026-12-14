# 21668: SymPy Live Shell  /app/handlers.py

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21668](https://github.com/sympy/sympy/issues/21668) |
| **State** | open |
| **Labels** | `Could Close`, `SymPy Live` |
| **Opened** | 2021-06-26 |
| **Updated** | 2021-06-26 |

## Body

```
xception in SymPy Live of type 
<type 'exceptions.TypeError'>
for reference the last 5 stack trace entries are
Traceback (most recent call last):
  File "/base/data/home/apps/s~sympy-live-hrd/66.426491309333028408/app/handlers.py", line 271, in post
    live.evaluate(statement, session, printer, stream)
  File "/base/data/home/apps/s~sympy-live-hrd/66.426491309333028408/app/shell.py", line 280, in evaluate
    exec code in statement_module.__dict__
  File "<string>", line 1, in <module>
TypeError: 'NoneType' object has no attribute '__getitem__'
```
