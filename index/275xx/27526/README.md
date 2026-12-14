# 27526: TensorProduct is not associative in all circumstances

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27526](https://github.com/sympy/sympy/issues/27526) |
| **State** | open |
| **Labels** | `physics.quantum` |
| **Opened** | 2025-01-29 |
| **Updated** | 2025-02-05 |

## Body

Tensor products are [associative](https://en.wikipedia.org/wiki/Tensor_product#Properties). This property _is_ reflected in sympy's `TensorProduct`, but there are situations where this breaks:

```python
from sympy import expand
from sympy.physics.quantum import Ket, qapply, TensorProduct, Dagger

k0 = Ket("0")
k1 = Ket("1")

#define some operators (outer products)
I = k0*Dagger(k0) + k1*Dagger(k1)
k = k0*Dagger(k0)

# Example 1: These are the same. So far so good.
res1 = TensorProduct(I, TensorProduct(k, k))
res2 = TensorProduct(I, k, k)
print(qapply(expand(res1, tensorproduct=True)))
print(qapply(expand(res2, tensorproduct=True)))

# Example 2: These are NOT the same, but should be.
res1 = TensorProduct(I, TensorProduct(k, k))*TensorProduct(TensorProduct(k, k), I)
res2 = TensorProduct(I, k, k)*TensorProduct(k, k, I)
print(qapply(expand(res1, tensorproduct=True)))
print(qapply(expand(res2, tensorproduct=True)))
```

I know that the second example could be "fixed" by simply using `qapply` before the problematic multiplication (since this would turn the second example into the first example), but I came across this problem during a longer computation where such a "fix" does not work. 

Sympy verion: Main as of today https://github.com/sympy/sympy/commit/f07466ae38d6f7985c4e9eec2c7dfff43fec3cf7


