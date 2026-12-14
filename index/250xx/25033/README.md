# 25033: CodeGen conditional statements

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25033](https://github.com/sympy/sympy/issues/25033) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-04-06 |
| **Updated** | 2023-04-06 |

## Body

Hi All,

Is there any way to assign a ternary operator through the CodeGen interface?  A model I am implementing essentially requires the step:

```
eqs = [Assignment(phi, phi_num),
        Assignment(phi_adj, [conditional]),  # Conditional should be -> (phi > 0.0) ? phi : 0.0;
        .....
        ]

```
This is to be wrapped to C++.  I've tried many things including the Piecewise function but nothing has yet produced the correct output.  

Any pointers in the right direction would be greatly appreciated.

Many Thanks!
