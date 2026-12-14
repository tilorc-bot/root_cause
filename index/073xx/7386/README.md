# 7386: Numerical root finding for higher order polynomails (20 or more) does not work

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7386](https://github.com/sympy/sympy/issues/7386) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2014-04-08 |
| **Updated** | 2018-02-16 |

## Body

Steps to reproduce:
- Download the two files `taylor.py` and `taylor.ipynb` from: https://gist.github.com/certik/10196463
- Run the notebook and you will see that the two cells [9] and [10] take forever: http://nbviewer.ipython.org/gist/certik/10196463/Taylor.ipynb
- The polynomial that we are trying to find roots of is in [7].
- The `lam.root(i, radicals=False)` takes forever (we need to fix this)
- Calling `.n()` on the `RootOf()` instance takes even longer, so it's completely useless.

You need Python 2.7.

Reported by [Peter Brady](http://www.linkedin.com/pub/peter-brady/82/648/7b3) from LANL.

What we need to do is have a robust and fast algorithm for determining all real and complex roots of a higher order polynomial. There are specialized algorithms, see e.g.: http://en.wikipedia.org/wiki/Root-finding_algorithm#Finding_roots_of_polynomials

For this particular application, we just need few digits, so that we can plot an accurate graph of the roots, so maybe 4 or 5 decimal digits. But it needs to work for polynomials up to 40 let's say. If we can do higher, that would be great, even something like couple hundred would be ideal.

