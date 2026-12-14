# 26864: How to define symbols which commute with only another set of symbols but not with others?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26864](https://github.com/sympy/sympy/issues/26864) |
| **State** | open |
| **Labels** | `Could Close` |
| **Opened** | 2024-07-26 |
| **Updated** | 2024-09-16 |

## Body

For example in quantum mechanics, we need operators which do not commute when they belong to the same HilbertSpace, but commmute with operators of a different HilbertSpace. I was initially trying to use:

```python
import sympy.physics.quantum as smq

H1 = smq.HilbertSpace()
H2 = smq.HilbertSpace()

a1 = smq.HermitianOperator("a1")
a0 = smq.HermitianOperator("a0")
a1.hilbert_space = H1
a0.hilbert_space = H1

b1 = smq.HermitianOperator("b1")
b0 = smq.HermitianOperator("b0")
b0.hilbert_space = H2
b1.hilbert_space = H2
``` 
But the above approach does not work, as the HlbertSpace class cannot create multiple different instances with separate parameters. In the above case I need `a1*a2 - a2*a1` to be non-zero but `a1*b1 - b1*a1` to be zero. But this is not the case. I came up with an alternative:

```python
def operator(name, subsys_index, num_subsystems):
    op_list = [smq.Operator(name) if i==subsys_index else smq.IdentityOperator() for i in range(num_subsystems)]
    return smq.TensorProduct(*op_list)

a1 = operator('a1', 0, 2)
a2 = operator('a2', 0, 2)

b1 = operator('b1', 1, 2)
b2 = operator('b2', 1, 2)
```
The above approach works:
```
smq.tensor_product_simp(a1*a2 - a2*a1), smq.tensor_product_simp(a1*b2 - b2*a1)
```
```
((a1*a2)xI - (a2*a1)xI, 0)
```
Though it is messy and I do not know an easy way to use this efficiently in complicated expressions. I also do not want the latex repr to print out the I all the times. Is there a way this can be done in a more streamlined way? Thank you!
