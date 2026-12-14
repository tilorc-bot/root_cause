# 15624: Allow multiple character NAMES in LaTeX to Sympy converter

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15624](https://github.com/sympy/sympy/issues/15624) |
| **State** | open |
| **Labels** | `parsing` |
| **Opened** | 2018-12-13 |
| **Updated** | 2019-02-13 |

## Body

The current LaTeX to Sympy converter assumes that all potential Symbols are single letter characters, with optional (multi-character) subscripts. Implicit multiplication is assumed for any multiple character names.
This is unfortunate since it is common (in Engineering topics at least) for multiple characters to be employed, for example Nu for Nusselt number, Re for Reynolds number, Ma for Mach number.

My request is for the Antlr4 grammar for the LaTeX to Sympy converter be enhanced to allow NAMES, comprised of multiple characters.
