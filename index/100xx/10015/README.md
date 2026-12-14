# 10015: Add FiniteMultiset object

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10015](https://github.com/sympy/sympy/issues/10015) |
| **State** | open |
| **Labels** | `Uncategorised`, `utilities` |
| **Opened** | 2015-10-20 |
| **Updated** | 2019-03-20 |

## Body

I just used collections.Counter, and even though it bills itself as a multiset, it isn't very good. It is missing several set operations (like subset), and it has some weird quirks (like you can do `Counter(a='b')` if you want, and `list(Counter)` doesn't give you what you would want: you have to do `list(Counter.elements())`). 

We should add a basic FiniteMultiset object (we could also support infinite ones too, although that gets more complicated, although we probably should call it that to open the possibility of it, and also to match the existing FiniteSet)

Mathematically, a multiset is the same as a set, except elements can appear multiple times (rigorously, it's a normal set where the elements are tuples `(x, n)` where `x` is the element and `n` is a positive integer representing the number of times `x` appears in the set). Our implementation should probably match that (although there are some better implementations out there that we could look at for inspiration). 

