# 9508: Almost a name conflict: `transpose`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9508](https://github.com/sympy/sympy/issues/9508) |
| **State** | open |
| **Labels** | `functions`, `matrices`, `matrices.expressions` |
| **Opened** | 2015-06-11 |
| **Updated** | 2020-02-02 |

## Body

Definitions:
`sympy.matrices.expressions.transpose` (matrix transposition)
`sympy.functions.elementary.complexes` (I'm unsure what this does, it this an adjoint followed by conjugating items when applied to a matrix?)

In the SymPy namespace, we have `Transpose` (from `matrices`) and `transpose` (from `complexes`).
This is bound to be confusing for people who work with complex matrices.

I'm not sure what the best course of action is.

