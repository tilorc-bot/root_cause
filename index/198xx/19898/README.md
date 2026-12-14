# 19898: In `CosetTable`, `scan_and_fill_c`, `scan`, `scan_c` should return immediately after calling the coincidence routine

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19898](https://github.com/sympy/sympy/issues/19898) |
| **State** | open |
| **Labels** | `combinatorics` |
| **Opened** | 2020-08-06 |
| **Updated** | 2020-08-09 |

## Body

Pr. Derek Holt added an erratum to the list http://homepages.warwick.ac.uk/~mareg/CGTHandbookErrors after a short email exchange.

```
Page 163, Procedure ScanAndFill, lines 10 and 11. $x_i^{-1}$ -> $x_j^{-1}$.
                                 There should be a `return;' after line 13. 
```

SymPy implements the routine as published in the book, with the `return` omitted. In our own implementation of the same pseudocode ( https://github.com/replab/replab ), not having that `return` led to the algorithm not terminating on some examples.

Now, this bug doesn't seem to be caught by the current tests in SymPy.

