# 17585: Tuples and ProductSets

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17585](https://github.com/sympy/sympy/issues/17585) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2019-09-06 |
| **Updated** | 2019-09-12 |

## Body

See also #17458 #17557 #17474 #17455 for background.

This issue is to clarify the definition of Tuple in SymPy. Should it follow the obvious Python definition or one of the more mathematical definitions?

The PR #17557 changes the behaviour of ProductSet. Currently a ProductSet flattens its arguments so that e.g. `ProductSet(ProductSet(A, A), ProductSet(B, B)) == ProductSet(A, A, B, B)` which leads to various inconsistencies such as:
```julia
In [3]: S1 = Reals*Reals                                                                                                          

In [4]: x1 = (pi, pi)                                                                                                             

In [5]: S2 = Integers*Integers                                                                                                    

In [6]: x2 = (1, 1)                                                                                                               

In [7]: x1 in S1                                                                                                                  
Out[7]: True

In [9]: x2 in S2                                                                                                                  
Out[9]: True

In [10]: (x1, x2) in S1 * S2                                                                                                      
Out[10]: False
```
In #17557 this is made consistent by giving ProductSet the following definition:

ProductSet Definition
----------

Definition 0: A `ProductSet(S[1], ..., S[n])` is the set of n-tuples `(x[1], ..., x[n])` such that `x[i] in S[i]`.

Although this is consistent it leads to some unintuitive results due to the left associativity of multiplication in Python. In Python we have `a*b*c = (a*b)*c` so for Sets this gives `S = Reals*Reals*Reals = (Reals*Reals)*Reals`. This means that S is not the set of 3 tuples of real numbers but rather the set of 2-tuples where the first element is a 2-tuple of real numbers and the second element is a real number. That is the elements are of the form `((x, y), z)` for real numbers x, y, z.

I've provided a flatten method so that `(Reals*Reals*Reals).flatten()` gives the set of flat 3-tuples `(x, y, z)` but that feels awkward. The change also means that `Reals**3 != Reals*Reals*Reals` and that there is no way to create `Reals**3` using multiplication (without calling `flatten`.

This comment by @sylee957 made me consider the possibility of defining this differently by changing the definition of `Tuple`: https://github.com/sympy/sympy/pull/17557#discussion_r321695576
I see two distinct choices for the *mathematical* interpretation of `Tuple` in SymPy and it isn't clear to me that SymPy has actually settled on a clear definition yet.

Choice 1
---------

Definition 1: A Tuple is defined as in Python and satisfies the following properties:
P1: A Tuple can only be equal to another Tuple
P2: Only Tuples of the same length are equal
P3: Tuples are equal only if all elements in corresponding positions are equal

This is the interpretation I automatically used in #17557 and the properties P1-3 are useful in many situations when implementing the Set routines. For example we always know that a set of 2-tuples and a set of 3-tuples are disjoint without further computation.

However this means that e.g. `((1, 2), 3) in Reals*Reals*Reals` rather than `(1, 2, 3)`. It also means (at least in #17557) that `1 not in Reals**1` (instead `(1,)` is a member of the set) and hence that `Reals != Reals**1`.

Choice 2
---------

A tuple is defined recursively from pairs as in some constructivist approaches. Here an n-tuple is defined so that `(x, y, z)` is simply a short-hand notation for the nested pairs `((x, y), z)`. There are variants of this idea but this one is left associative like multiplication in Python:

Definition 2: A tuple `(x[1], ..., x[n])` is the ordered pair `((x[1], ..., x[n-1]), x[n])`.

Under this interpretation it is fine to say that `(1, 2, 3)` is an element of `Reals*Reals*Reals` because the former is equivalent to `((1, 2), 3)` and the latter is `(Reals*Reals)*Reals`. This definition does not allow us though to distinguish between `(1, 2, 3)` and `((1, 2), 3)`. For example a tuple `(x, 3)` can be equal to a tuple `(1, 2, 3)` provided `x=(1, 2)` so it is not possible to conclude that tuples are unequal purely from length. Some versions of this definition even allow that a 1-tuple `(x,)` is simply the element `x` which can be consistent with identifying `Reals**1` with `Reals` and saying that `1 in Reals**1`.

The potential downsides of this idea is that we would have to allow `(1, 2, 3)` and `((1, 2), 3)` to be equivalent in all situations. Although the recursive nature of the definition will make some things easier to compute the complication of not even knowing the "length" of a tuple will make others harder. Possibly this definition would require identifying a 1-tuple with its element which could naturally make sense but also might be awkward in situations where Tuple is used to represent a Python tuple.

Question
---------

In #17557 I've used choice 1 above which is to say that a Tuple is interpreted the same way that Python treats tuples. This leads to some results that are unintuitive like the distinction between `Reals**3` and `Reals*Reals*Reals` which I've never seen in a mathematical text. Thinking about this now I can only think of ProductSet and ImageSet as the places where Tuples are given any mathematical interpretation in SymPy which means that the behaviour there effectively specifies the *definition* of a Tuple. (The recently added #17474 means that Lambda is also relevant here.)

I think that the most important thing is just that we have clear definitions but since there is a choice to be made here I thought I would spell it out since #17557 fixes particular definitions and I want to know what others think of them.
