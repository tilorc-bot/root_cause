# 28766: Hadamard product: \circ or \odot ?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28766](https://github.com/sympy/sympy/issues/28766) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2025-12-14 |
| **Updated** | 2025-12-20 |

## Body

We currently use $\circ$ (`\circ`) to represent Hadamard products, both in the docs and in the printers.

[Wikipedia](https://en.wikipedia.org/wiki/Hadamard_product_(matrices)) uses $\odot$ (`\odot`) instead.

Same question with Hadamard power.

`\odot` appears to be more frequent. Shall we switch notation in SymPy?
