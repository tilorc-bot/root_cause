# 27026: `parse_latex` is bound to a specific version of `antlr4`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27026](https://github.com/sympy/sympy/issues/27026) |
| **State** | open |
| **Labels** | `parsing.latex` |
| **Opened** | 2024-09-01 |
| **Updated** | 2025-05-03 |

## Body

From `.../site-packages/sympy/parsing/latex/_parse_latex_antlr.py`

```
def parse_latex(sympy):
    antlr4 = import_module('antlr4')

    if None in [antlr4, MathErrorListener] or \
            not version('antlr4-python3-runtime').startswith('4.11'):
        raise ImportError("LaTeX parsing requires the antlr4 Python package,"
                          " provided by pip (antlr4-python3-runtime) or"
                          " conda (antlr-python-runtime), version 4.11")
```

This : 

- binds `sympy` to a very specific (and now obsolete) version of `antlr4`, and
- gives a misleading eror message in case of version mismatch.

Of note : #25031 suggests to pin the system's version of `antlr4-python3-runtime` to the 4.10 version (now superseded). This is unacceptable. It could be applied to a `sympy` dedicated venv, but cannot reasonably applied systemwide (for other uses of sympy).

FWIW : 

```
charpent@zen-book-flip:~$ sage -pip list | grep antlr4
antlr4-python3-runtime        4.13.2
```

Gravity : (serious) pain in the ass...
