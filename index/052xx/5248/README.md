# 5248: "elementary" functions are not all mathematically elementary

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5248](https://github.com/sympy/sympy/issues/5248) |
| **State** | open |
| **Labels** | `Bug`, `functions`, `imported` |
| **Opened** | 2011-01-11 |
| **Updated** | 2021-11-19 |

## Body

There are a lot of functions defined in sympy/functions/elementary that are not elementary in the mathematical sense.  See http://en.wikipedia.org/wiki/Elementary_function .

The following are not elementary (mathematically):

- Everything in complexes.py
- Everything in piecewise.py
- max_ and min_ (from miscellaneous.py)
- Everything in integers.py
- MrvLog and LambertW in exponential.py

Maybe it isn't too big of a deal, but it has bothered me for some time that these functions are in a directory named "elementary" when they are not in fact so.

Original issue for #5248: http://code.google.com/p/sympy/issues/detail?id=2149
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

