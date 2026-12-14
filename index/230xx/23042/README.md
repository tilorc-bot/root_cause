# 23042: Deprecate additional_translations parameter in Wolfram Mathematica's parser

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23042](https://github.com/sympy/sympy/issues/23042) |
| **State** | open |
| **Labels** | `parsing` |
| **Opened** | 2022-02-08 |
| **Updated** | 2022-02-17 |

## Body

Deprecate additional_translations parameter in Wolfram Mathematica's parser.

The new Wolfram Mathematica parser is too complex to be customized by a simple dictionary. A better mechanism is provided by employing Mathematica's `FullForm`.
