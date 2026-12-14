# 6662: Implement faster combinatorial enumeration algorithms

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6662](https://github.com/sympy/sympy/issues/6662) |
| **State** | open |
| **Labels** | `Enhancement`, `combinatorics`, `imported` |
| **Opened** | 2012-12-17 |
| **Updated** | 2024-12-14 |

## Body

Several of the functions in utilities/iterables.py use algorithms
which generate objects (permutations, etc) from a large class, and
then filter to return just those satisfy some condition.  In many
cases, there are much [faster algorithms available](https://hal.inria.fr/hal-00824068/file/704-4975-1-PB.pdf). 

The ones I am aware of are multiset_partitions, derangements, and
involutions, but I suspect there are more. 

I have coded the core of a faster algorithm for multiset_partitions,
but am filing this issue first to verify that this is a worthwhile
change, and also to check what plans there are/should be for the other
ones.

(If this discussion would be better on the group/mailing list, let me
know and I will move it over there.)

Derangements has a TODO comment to implement an ECO version. 
This is probably the one case where a generate-and-filter approach is
pretty good.  In the limit, about 37% (1/e) of permutations are
derangements.  (At least for the set case -- I don't know how the
ratio works for for multisets.)  At any rate, if the generation is
fast, the filter doesn't multiply the cost too badly.

Involutions are far more rare -- for n=12, only about 1 in 3400
permutations is an involution.  Hence, directly generating involutions
could make a huge difference.

I am attaching a first pass at an implementation of an enumerator for
multiset partitions.  I am pretty confident on the correctness and
performance of the base algorithm, but would appreciate input on how
best to integrate it into sympy.

In particular -

* Naming - should I just put underscores in front of
  multiset_partitions_taocp and its visitor functions, and then wire
  it in to the multiset_partitions function?  Or, are there other ways
  to manage the namespace?  Any input on function names, etc., would be 
  welcome.

* Should this go in iterables?  That file is already more than 2000
  lines, and this would expand it noticeably.

* Interface?  I represent a multiset as a list of (element,
  multiplicity) pairs.  In other places in sympy, multisets are
  represented as maps or as lists with duplicates.  Should we
  standardize on one representation?  One advantage for a list of
  pairs, especially for a low-level routine like this, is that the
  position in the list gives a well defined ordering, without having
  to look at the elements themselves.

* Level of code.  Knuth's psuedocode translates into rather low-level
  Python.  Don't know if there is much to be done about it, short of a
  full reimplementation.

* Documentation - I put in a rather long introductory comment to
  introduce the algorithm and data structures.  I don't want to just point the
  reader to Knuth, since his description is rather terse.  But, is
  this level of commenting going overboard?

* I know that the doc strings need to be reformatted, and the tests are
  not in sympy format (and they are also too slow).  I will attend to
  that when I make a branch and pull request, but would appreciate
  some some input on these high level issues first.
```

Original issue for #6662: http://code.google.com/p/sympy/issues/detail?id=3563
Original author: https://code.google.com/u/107622745457661818556/
```

______
see also [this](http://v.vincent.u-bourgogne.fr/0ABS/0ART/der_end_end.pdf) for derangements
