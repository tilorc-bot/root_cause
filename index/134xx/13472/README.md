# 13472: vector: Use of scale factors

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13472](https://github.com/sympy/sympy/issues/13472) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2017-10-17 |
| **Updated** | 2019-02-28 |

## Body

In #12261 I mentioned the use of scale factors when computing differential operators. There
is a list [here](https://en.wikipedia.org/wiki/Orthogonal_coordinates#Table_of_orthogonal_coordinates)

I use that approach in the following notebook

http://nbviewer.jupyter.org/github/nicoguaro/notebooks_examples/blob/master/Vectors_operators.ipynb

I should also add, that I am interested in using this operators in tensors that might be of higher order, mainly, second order tensors and vectors, though.
