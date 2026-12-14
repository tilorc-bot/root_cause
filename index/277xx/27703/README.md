# 27703: physics.quantum: Cannot multiply TensorProducts of sums

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27703](https://github.com/sympy/sympy/issues/27703) |
| **State** | open |
| **Labels** | `physics.quantum` |
| **Opened** | 2025-03-06 |
| **Updated** | 2026-01-14 |

## Body

I get an exception when multiplying `TensorProduct`'s containing sums of `Ket`'s or `Bra`'s 
```python
from sympy.physics.quantum import Ket, TensorProduct, Operator, Dagger

psi1 = Ket("1")
psi2 = Ket("2")

sum_state = psi1 - 2*psi2
print(Dagger(psi1)*sum_state) # Ok
print(TensorProduct(Dagger(psi1), Dagger(psi1))*TensorProduct(psi2, psi2)) # Also ok
print(TensorProduct(Dagger(psi1), Dagger(psi1))*TensorProduct(sum_state, psi2)) #Exception
```

results in 
```
TypeError                                 Traceback (most recent call last)
Cell In[3], line 11
      9 print(Dagger(psi1)*sum_state) # Ok
     10 print(TensorProduct(Dagger(psi1), Dagger(psi1))*TensorProduct(psi2, psi2)) # Also ok
---> 11 print(TensorProduct(Dagger(psi1), Dagger(psi1))*TensorProduct(sum_state, psi2)) #Exception

...

File .../sympy/physics/quantum/transforms.py:166, in <listcomp>(.0)
    164 if len(a.args) == len(b.args):
    165     if a.kind == BraKind and b.kind == KetKind:
--> 166         return tuple([InnerProduct(i, j) for (i, j) in zip(a.args, b.args)])
    167     else:
    168         return (TensorProduct(*(i*j for (i, j) in zip(a.args, b.args))), )

File .../sympy/physics/quantum/innerproduct.py:79, in InnerProduct.__new__(cls, bra, ket)
     77 from sympy.physics.quantum.state import KetBase, BraBase
     78 if not isinstance(ket, KetBase):
---> 79     raise TypeError('KetBase subclass expected, got: %r' % ket)
     80 if not isinstance(bra, BraBase):
     81     raise TypeError('BraBase subclass expected, got: %r' % ket)

TypeError: KetBase subclass expected, got: |1> - 2*|2>
```

Sympy version: 1.14.dev0
