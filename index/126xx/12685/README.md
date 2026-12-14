# 12685: [matrices] Rename `jordan_cell` to `jordan_block`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12685](https://github.com/sympy/sympy/issues/12685) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2017-05-29 |
| **Updated** | 2019-03-07 |

## Body

What sympy calls `jordan_cell` is more commonly called `jordan_block`.  For example, wikipedia has no redirect for "Jordan cell" but "Jordan block" sends you to the relevant page.  Google searches for "Jordan block" immediately show relevant results, while "Jordan cell" shows mostly irrelevant results.  Further, these functions are only used in `matrices` in sympy.

I propose renaming `jordan_cell` and `jordan_cells` to `jordan_block` and `jordan_blocks` and deprecating the old names.

Further investigation on wikipedia shows that a cognate of the word "block" is also used in Spanish, French, and German when talking about Jordan normal form.
