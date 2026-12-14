# 22105: Use autoapi for the internal reference documentation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22105](https://github.com/sympy/sympy/issues/22105) |
| **State** | open |
| **Labels** | `Documentation`, `GSoD` |
| **Opened** | 2021-09-16 |
| **Updated** | 2024-02-08 |

## Body

@nanjekyejoannah didn't mention it, but we will have a section "internal reference" section which will document all functions in SymPy, both public and private, and will be organized completely based on the code structure. We can use a tool like autoapi and autosummary to generate this automatically (see https://stackoverflow.com/questions/2701998/sphinx-autodoc-is-not-automatic-enough/).
