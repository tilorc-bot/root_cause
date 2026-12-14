# 28172: Drawing function in Column module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28172](https://github.com/sympy/sympy/issues/28172) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-06-20 |
| **Updated** | 2025-06-20 |

## Body

Currently in the Column module, it is hard for the user to visualize exactly what they are building. To help with this, a drawing function can be useful. This function would display the column object, along with the applied supports and loads. Telescope hinges should also be correctly modeled, showing a discontinuity in the column. A drawing function has already been modeled for the Beam module, therefore large parts of the code can be reused.

@tom-van-woudenberg
