# 26893: [DOC] conf.py uses old syntax for `source_suffix`, a dict value is now preferred by Sphinx

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26893](https://github.com/sympy/sympy/issues/26893) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-08-01 |
| **Updated** | 2024-08-01 |

## Body

Probably not at all an issue, but documenting in case a problem arises in future.

During build of docs via Sphinx 8 (localized to French).
```
Conversion de  `source_suffix = '.rst'` en `source_suffix = {'.rst': 'restructuredtext'}`.
```

The `source_suffix` Sphinx configuration expects a dict and accepts a string only for backward compatibility.

cf https://github.com/sphinx-doc/sphinx/pull/12584.

I don't know if this backward compatibility is here to stay, but maybe at some point consider using the newer syntax.
