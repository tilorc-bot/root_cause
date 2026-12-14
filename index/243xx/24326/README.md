# 24326: Error when printing tensor expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24326](https://github.com/sympy/sympy/issues/24326) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2022-11-29 |
| **Updated** | 2024-09-03 |

## Body

When printing a tensor expression involving a non numeric coefficient, sympy crashes. For example

```python
import sympy
from sympy.tensor.tensor import TensorIndexType, TensorIndex, TensorHead

Lorentz = TensorIndexType('Lorentz', dummy_name='L')
mu = TensorIndex('mu', Lorentz)
A = TensorHead('A', [Lorentz])

sympy.pprint(sympy.I * A(mu))
```

The last line crashes in [`_get_args_for_traditional_printer`](https://github.com/sympy/sympy/blob/cdef6fcbfc12008d0de65ecd8ed21d1912e77e5d/sympy/tensor/tensor.py#L3632) because of a comparison to numeric 0.

Maybe the corresponding line could be changed to

```python
if self.coeff.is_real and self.coeff < 0:
    # Prettify accordingly
else:
    # Thats OK
```
