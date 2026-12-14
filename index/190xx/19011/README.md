# 19011: Support for reducible Markov chains

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19011](https://github.com/sympy/sympy/issues/19011) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2020-03-29 |
| **Updated** | 2020-11-27 |

## Body

The current code in `master` gives good results for irreducible Markov chains. However, some inconsistencies are there with reducible Markov chains. See examples below.

```python
>>> from sympy.stats import DiscreteMarkovChain, TransitionMatrixOf
>>> from sympy import Matrix, MatrixSymbol, Eq
>>> from sympy.stats import P
>>> T = Matrix([[1/2, 1/2, 0, 0],[1/2, 1/2, 0, 0], [0, 0, 1/4, 3/4], [0, 0, 1/5, 4/5]]) # example taken from [1]
>>> X = DiscreteMarkovChain("X", [0, 1, 2, 3], T)
>>> X
DiscreteMarkovChain(X, FiniteSet(0, 1, 2, 3), Matrix([
[0.5, 0.5,    0,    0],
[0.5, 0.5,    0,    0],
[  0,   0, 0.25, 0.75],
[  0,   0,  0.2,  0.8]]))
>>> X.limiting_distribution
Matrix([[0.5, 0.5, 0, 0]])
>>> X.limiting_distribution
Matrix([[0.5, 0.5, 0, 0]])
>>> T = Matrix([[1, 0, 0, 0, 0],[1/2, 0, 1/2, 0, 0], [0, 1/2, 0, 1/2, 0], [0, 0, 1/2, 0, 1/2], [0, 0, 0, 0, 1]]) # example taken from 2
>>> Y = DiscreteMarkovChain("X", [0, 1, 2, 3, 4], T)
>>> Y.limiting_distribution
Matrix([[1.0 - 1.0*w[4], 0, 0, 0, w[4]]])
```

In the first case, an error should have been thrown stating that unique solution doesn't exist.
In the second case, an error should have been thrown stating that not even a single solution exist.

Morever, support for finding communication classes for Markov chains should be added, may be by using algorithms for strongly connected components with transition matrix acting as adjacency matrix of a graph.

References

.. [1] [Discussions on mailing lists](https://groups.google.com/d/msgid/sympy/d42e6bf4-4164-40c3-b1f0-1ed4e502d5d9%40googlegroups.com?utm_medium=email&utm_source=footer)
.. [2] https://galton.uchicago.edu/~yibi/teaching/stat317/2014/Lectures/Lecture4_6up.pdf
