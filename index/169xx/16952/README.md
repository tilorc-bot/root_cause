# 16952: Tensor replace_with_arrays index problem

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16952](https://github.com/sympy/sympy/issues/16952) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2019-06-03 |
| **Updated** | 2019-06-03 |

## Body

The following code gives an error in "k,j" case, but throws an error in "j,k" case:
`from sympy.tensor.tensor import *
repl = {}

ind = TensorIndexType('ind', dummy_fmt='ind', dim=2, metric=False)
repl[ind] = [[1, 0], [0, 1]]
i,j,k = tensor_indices('i,j,k', ind)

t = tensorhead('t', [ind, ind], [[1],[1]])
repl[t(i,j)] = [[0, 0], [0, 0]]

print(t(k,j).replace_with_arrays(repl, [k,j]))
print(t(j,k).replace_with_arrays(repl, [j,k]))`
