# 5350: quantum.spin.J?Ket ambiguous printing

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5350](https://github.com/sympy/sympy/issues/5350) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `physics.quantum`, `printing` |
| **Opened** | 2011-03-31 |
| **Updated** | 2021-11-19 |

## Body

When using both JzKet and JxKet with the same j and m arguments the output for both is |j,m>. It's messy and hard to read/understand the output.

It's worse when working with 1/2 spin systems as one needs J_xyz_Ket(1/2,+-1/2) and for all 6 of those kets there are only two output strings |1/2,1/2> and |1/2,-1/2>.

And if I want for some reason u=JzKet(1/2,1/2) + JxKet(1/2,1/2) the output will be the unhelpful |1/2,1/2> + |1/2,1/2>.

Maybe there should be a way to change the content of the brackets for any quantum.State (or quantum.Ket) independently?

Original issue for #5350: http://code.google.com/p/sympy/issues/detail?id=2251
Original author: https://code.google.com/u/100157245271348669141/

