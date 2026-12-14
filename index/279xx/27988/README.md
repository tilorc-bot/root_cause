# 27988: is_hermitian can't determine if A*Dagger(A) is hermitian

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27988](https://github.com/sympy/sympy/issues/27988) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2025-04-24 |
| **Updated** | 2025-04-25 |

## Body

Hi, 

I was trying to evaluate `(A*Dagger(A)).is_hermitian` with sympy but the `is_hermitian` method returns None and I think that it should return True because $`A \cdot A^\dagger`$ is hermitian.

```python
from sympy.physics.quantum import Operator, Dagger

A = Operator("A")

B = A*Dagger(A)

print(B.is_hermitian)  # return None I think that it should return True
```
