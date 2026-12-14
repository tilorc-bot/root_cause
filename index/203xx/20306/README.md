# 20306: Latex Parser interpreting 'e' and 'pi' as free symbols rather than special characters

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20306](https://github.com/sympy/sympy/issues/20306) |
| **State** | open |
| **Labels** | `parsing.latex` |
| **Opened** | 2020-10-20 |
| **Updated** | 2025-08-19 |

## Body

Using the parse_latex command, 'e' and 'pi' are not interpreted correctly. A work around of 

result = result.subs({"e":sy.E, "pi":sy.pi})

resolves the issue as suggested here: 

https://groups.google.com/g/sympy/c/vw6PnI5O4n0

