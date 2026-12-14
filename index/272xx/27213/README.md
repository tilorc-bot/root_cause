# 27213: 【sympy.physics.quantum】Bug: TensorProduct(A, B, C, D, E) != TensorProduct(TensorProduct(A, B, C), D, E)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27213](https://github.com/sympy/sympy/issues/27213) |
| **State** | open |
| **Labels** | `physics.quantum` |
| **Opened** | 2024-10-31 |
| **Updated** | 2024-11-08 |

## Body

Hi,

I am using the **quantum** package to do symbolic calculation involving quantum state and operators (in Dirac notation).
As indicated in the title, it seems SymPy cannot treat a tensor product inside a tensor product as a usual tensor product object.

# Codes below

```
from sympy import symbols
from sympy import Symbol
from sympy.physics.quantum import State, Bra, Ket, TensorProduct, qapply, \
IdentityOperator, tensor_product_simp
from sympy.physics.quantum.tensorproduct import tensor_product_simp_Mul
from sympy.physics.quantum.dagger import Dagger
from sympy.physics.quantum.boson import BosonOp, BosonFockKet, BosonFockBra, \
    BosonCoherentKet, BosonCoherentBra

xi = Symbol(r'\xi', complex = True)
sqv_ket = Ket(xi) # A squeezed state
vac = BosonFockKet(0) # Vacuum state

# Some quantum state
psiq = Symbol(r'\psi_q') 
psiq = TensorProduct(vac,sqv_ket,vac)

# Another quantum state
Psiq = Symbol(r'\Psi_q') 
Psiq = tensor_product_simp_Mul(TensorProduct(psiq,vac,vac))

tt = TensorProduct(vac,sqv_ket,vac,vac,vac) # A state for test
```
It can be seen that the result of ```tt == Psiq``` is 'False', despite that they just look the same.
![Image](https://github.com/user-attachments/assets/76a9c03f-1c18-4452-89cc-473031eac23f)



If we check carefully, however, we can see (in the picture below)
![Image](https://github.com/user-attachments/assets/e0268995-c54f-4615-9d76-1c92ff0c79fe).
I tried expand(), but it doesn't work, either.

They should be the same, but SymPy doesn't recognize this.


