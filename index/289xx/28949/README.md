# 28949: tensor.TensExpr.replace_with_arrays() fails for specific order of indices

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28949](https://github.com/sympy/sympy/issues/28949) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2026-01-15 |
| **Updated** | 2026-02-08 |

## Body

In the following tensor expressoin

$$
M^l{}_{mk}M^k{}_{ij},
$$ 

the specific order of the indices used to replace $M$ seems to matter. The following is test with sympy version '1.15.0.dev'

```
# Tested with sympy version '1.15.0.dev'
from sympy.tensor.array import Array
from sympy.tensor.tensor import TensorIndexType, TensorHead, tensor_indices, tensor_heads
from sympy.matrices import diag

L = TensorIndexType("L")
i, j, k, l, m = tensor_indices("i j k l m", L)
M = TensorHead("M", [L]*3)

# Product of rank-3 tensors with contractions in replacements
expr = M(l, -m, -k) * M(k, -i, -j) 
repl = {M(i, -k, -l): Array.zeros(2,2,2), L: diag(1, 1)}
assert expr._extract_data(repl) == ([l, -m, -i, -j], Array.zeros(2,2,2,2))
```
Output:
```
ValueError: incompatible indices: [l, -m, -L_0] and [i, -m, l]
```

