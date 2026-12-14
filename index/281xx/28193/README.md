# 28193: Integrate Column Module into Structure2D to Enable Full Horizontal Reaction Analysis

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28193](https://github.com/sympy/sympy/issues/28193) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-06-30 |
| **Updated** | 2025-06-30 |

## Body

The current Structure2D PR #27130  uses the Beam module—correctly computing vertical reactions and bending moments. However, for horizontal reactions, it uses only a simplified Newton’s law approach and solves for just one horizontal reaction, regardless of the number of support points. This restricts the analysis to trivial cases and limits its ability to model real-world problems with multiple supports.

Recently the Column module has been implemented and ready for review in a separate PR #28138 .and now this can be integrated with Structure2d for horizontal analysis
