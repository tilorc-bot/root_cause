# 3461: Possible speed improvements to core

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#3461](https://github.com/sympy/sympy/issues/3461) |
| **State** | open |
| **Labels** | `Enhancement`, `core.cache`, `imported`, `series` |
| **Opened** | 2007-09-15 |
| **Updated** | 2021-11-19 |

## Body

bc.. The attached module contains a basic implementation of rational numbers,
symbols, add, mul, pow, and expand. It runs essentially all tests from
test_arit.py that do not involve assumptions, series, etc, and runs those
tests 8x faster than the current SymPy core on my computer. It still seems
to be slightly faster on a repeated run (i.e., after SymPy's memoization
has set in). With full memoization, the improvement factor for a first run
ought to be slightly lower, while consequent runs should have similar speed
to the current SymPy core.

The main speed improvements come from:
- Removing assumption propagation and not overriding **getattr**. These
  won't be needed with the planned new assumptions model.
- Optimizing **add** and **mul** for binary operations, entirely avoiding
  flatten_sum and flatten_product in simple cases.
- Avoiding creating Rational instances in intermediate calculations (direct
  arithmetic on pairs of ints is used instead).
- Using special boolean attributes like is_rat, is_symbol, etc, instead of
  isinstance calls which are annoyingly expensive in Python. This has the
  additional advantage of making type-checking code much more compact. (Where
  necessary, attribute accesses can be wrapped in try/except AttributeError
  clauses to allow interoperation with non-Basic objects.)
- Composite expressions inherit from tuple instead of carrying a tuple as
  an attribute. Although this turned out to improve performance substantially
  in my first tests, subsequent functionality additions may have reduced the
  benefit to the point where it only serves to reduce flexibility. Further
  testing might be needed here.

The trickiest part is comparisons. On one hand, relational operators must
return usable Equality/Inequality objects, but on the other hand, fast
sorting is crucial for flattening sums and products. Repeatedly creating
Equality/Inequality objects inside sort() is a big waste of time. In the
current SymPy core, this is solved by using the Basic.compare function for
sorting. However, most comparisons being made on simple Symbols, I found
that low-overhead implementations of Symbol.**eq**/**gt**/**gt** along with
optimized instantiation and **nonzero** testing of Inequality objects (by
subclassing from int) was even faster. Again, this speed hack might result
in too much code bloat to be worth any performance gains.

Another thing: Add and Mul don't implement arithmetic with special objects
like infinities, noncommutatives and O's. Instead such operations are
delegated on to classes that set flags for overriding arithmetic. This
design could be useful to allow extensions of SymPy's arithmetic to be
defined in library or user code.

Some rather more tangential features I've been working on have been
stripped out. The code is very hackish in structure and poorly documented,
which I'll have to apologize for. The idea is not to remove the existing
SymPy core and start over, but to figure out whether and how these speed
improvements can be applied to the existing core without losing
functionality or making things too complicated.

p. Original issue for "#3461":https://github.com/sympy/sympy/issues/3461: "http://code.google.com/p/sympy/issues/detail?id=362":http://code.google.com/p/sympy/issues/detail?id=362

p. Original author: "https://code.google.com/u/111502149103757882156/":https://code.google.com/u/111502149103757882156/

