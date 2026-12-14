# 28171: Variable cross-sectional properties in Column module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28171](https://github.com/sympy/sympy/issues/28171) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-06-20 |
| **Updated** | 2025-06-20 |

## Body

The column module currently assumes that the elastic modulus and area are constant along the whole element. In practice this is not always the case. Columns of different connected materials can lead to jumps in E, for example. Tapered columns are also common in practice, these are elements with increasing area. An example of a tapered column is as follows:

![Image](https://github.com/user-attachments/assets/3913b13f-2191-40e5-b0b6-9abb74041407)

In this case, area A is a function of location x, which leads to complexities in the load equation.

@tom-van-woudenberg
