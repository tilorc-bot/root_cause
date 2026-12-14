# 6929: SymPy Live settings should start closed in the Sphinx extension

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6929](https://github.com/sympy/sympy/issues/6929) |
| **State** | open |
| **Labels** | `Bug`, `Documentation`, `SymPy Live`, `imported` |
| **Opened** | 2013-05-17 |
| **Updated** | 2021-11-19 |

## Body

```
When the SymPy Live console in the Sphinx extension opens, the settings are open by default. But it would be cleaner if they were closed by default.

I looked at the javascript, and I think it is trying to do this with shell.toggleSettings() at the end of the file, but it doesn't work for some reason.
```

Original issue for #6929: http://code.google.com/p/sympy/issues/detail?id=3830
Original author: https://code.google.com/u/asmeurer@gmail.com/

