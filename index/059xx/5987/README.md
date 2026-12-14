# 5987: Fix docstrings to work with Sphinx

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5987](https://github.com/sympy/sympy/issues/5987) |
| **State** | open |
| **Labels** | `Bug`, `Documentation`, `imported` |
| **Opened** | 2011-12-01 |
| **Updated** | 2021-11-19 |

## Body

```
This is somewhat blocked on issue 5696 , but there are docs already in Sphinx that need fixing too.

Basically, all docs should look good in Sphinx, and also in plain text.  With the numpydoc extension, many things are automatically converted to Sphinx. These should not use Sphinx syntax, since this looks better in plain text. Also, headings should be underlined with =, like

Examples
========

And of course, there should be no warnings when the docs build.

For Code-In, create one task per module.
```

Original issue for #5987: http://code.google.com/p/sympy/issues/detail?id=2888
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #5696

