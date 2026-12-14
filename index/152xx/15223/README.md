# 15223: Application destroyed message in bin/test

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15223](https://github.com/sympy/sympy/issues/15223) |
| **State** | open |
| **Labels** | `Testing`, `plotting` |
| **Opened** | 2018-09-12 |
| **Updated** | 2019-01-31 |

## Body

While running the bin/test we get the message in `test_plot.py` and `test_plot_implicit.py` : 

```"ttk::ThemeChanged"
can't invoke "event" command: application has been destroyed
    while executing
"event generate $w <<ThemeChanged>>"
    (procedure "ttk::ThemeChanged" line 6)
    invoked from within
```

Is this a redundant test?
