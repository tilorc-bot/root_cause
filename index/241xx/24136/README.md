# 24136: plot_implicit no legend & label support

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24136](https://github.com/sympy/sympy/issues/24136) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2022-10-14 |
| **Updated** | 2023-01-18 |

## Body

This is not working
`tmp1=sympy.plot_implicit(f, label='foo', legend=True, show=False)`
error
`No artists with labels found to put in legend.  Note that artists whose label start with an underscore are ignored when legend() is called with no argument.`

