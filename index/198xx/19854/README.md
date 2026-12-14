# 19854: parsing Dirac notation of bra ket from Latex

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19854](https://github.com/sympy/sympy/issues/19854) |
| **State** | open |
| **Labels** | `parsing` |
| **Opened** | 2020-07-29 |
| **Updated** | 2020-08-16 |

## Body

Sympy is capable of handling the bra ket Dirac notation and printing that to Latex. However, the Latex parser does not seem to handle conventional representations for bra ket notation.

    >>> import sympy
    >>> sympy.__version__
    '1.5.1'
    >>> from sympy.parsing.latex import parse_latex

First I'll try parsing a bra

    >>> sympy.srepr(parse_latex("\\langle a |"))
    "Mul(Symbol('a'), Symbol('langle'))"

That output isn't what I intended. What if I convert the bra to Latex?

    >>> from sympy.physics.quantum.state import Ket, Bra
    >>> sympy.latex(Bra('a'))
    '{\\left\\langle a\\right|}'

That works. Can I use that as input to the Latex parser?

    >>> sympy.srepr(parse_latex("{\\left\\langle a\\right|}"))
      ...
      File "/usr/local/lib/python3.6/dist-packages/sympy/parsing/latex/_parse_latex_antlr.py", line 57, in syntaxError
        raise LaTeXParsingError(err)
    sympy.parsing.latex.errors.LaTeXParsingError: I don't understand this
    {\left\langle a\right|}
    ~~~~~~~~~~~~~~~~~~~~~^

