# 16137: Logic equation suggestions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16137](https://github.com/sympy/sympy/issues/16137) |
| **State** | open |
| **Labels** | `logic`, `printing` |
| **Opened** | 2019-03-02 |
| **Updated** | 2019-07-16 |

## Body

While working a bit with the logic module I ran into a few things that can be improved:

 - [x] After (If) #15912 is merged, `simplify` will no longer rewrite Xor to And/Or. However, it would be useful if `.rewrite(And)` is available. (I tried adding `_rewrite_as_And` but that wasn't called. With that said, I am not completely sure that it is the correct way.)

 - [ ] It is useful to be able to  rewrite SOP and POS expressions using de Morgans law. https://en.wikipedia.org/wiki/De_Morgan%27s_laws Maybe this should be added as a switch to `SOPterm` and `POSterm` as it may be tricky to apply it to general boolean expressions. 

 - [x] With #16133 terms can be specified with integers. An additional improvement is to allow `'-'` for don't care values, so e.g., `minterms  = [[1, '-']]` is interpreted as `[[1, 0], [1, 1]]` (there may be a better value to use).

 - [ ] It will be be useful to implement a specific LaTeX printer for logic expressions to get the expression in the format usually used when dealing with digital circuits. "invisible times" for And and + for Or, either conjugate line or prime for Not, `\oplus` for Xor. This can most likely be done rather easily by inheriting the LaTeX printer and just change the relevant methods.

 - [ ] The ability to automatically generate LaTeX Karnaugh maps and truth tables can be added. Truth tables can be plain tables and for Karnaugh maps one may use e.g. https://github.com/2pi/karnaugh-map If prime implicants are optionally generated it is even better.
