# 26167: Issue of conflict between simplify() and tensor_product_simp() in【physics.quantum】.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26167](https://github.com/sympy/sympy/issues/26167) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-02-02 |
| **Updated** | 2024-02-04 |

## Body

It seems 'simplify(tensor_product_simp(expval_n_sqr_q_tot)) == tensor_product_simp(expval_n_sqr_q_tot)' gives FALSE,
while 'nsimplify(tensor_product_simp(expval_n_sqr_q_tot)) == tensor_product_simp(expval_n_sqr_q_tot)' gives TRUE!
This essentially means 
![image](https://github.com/sympy/sympy/assets/158588356/11dbf79f-4581-48ea-8ef8-d9f0064d2ab9)
and
![image](https://github.com/sympy/sympy/assets/158588356/9830d6a6-f7df-4ef2-9033-d3524650bb48)
are not treated interchangeably, in terms of calling subs() for substitution.
Working example below.

# Header
from sympy import symbols
from sympy import Symbol
from sympy import simplify, nsimplify	
from sympy.physics.quantum import State, Bra, Ket, TensorProduct, qapply, \
tensor_product_simp
from sympy.physics.quantum.boson import BosonOp, BosonFockKet, BosonFockBra
from sympy.physics.quantum.dagger import Dagger
from sympy.physics.quantum.boson import BosonOp

# Symbols
a0, a1, b = symbols(r'a_0,a_1,b')
n0 = Symbol(r'n_0', negative = False, integer = True)
n1 = Symbol(r'n_1', negative = False, integer = True)
nb = Symbol(r'n_b', negative = False, integer = True)

# Annihilation operators for mode 0, 1 and b
a0 = BosonOp(a0)
a1 = BosonOp(a1)
b = BosonOp(b)

# State kets
xi = Symbol(r'\xi', complex = True)
ket_n0 = BosonFockKet(n0)
ket_n1 = BosonFockKet(n1)
ket_nb = BosonFockKet(nb)
sqv_ket = Ket(xi) # Standing for a squeezed state
psiq = TensorProduct(ket_n0,sqv_ket,ket_nb) 
psiq = psiq.subs({n0:0, nb:0})

# Some operators
n1 = qapply(Dagger(a1)*a1, dagger = True)
n1_sqr = qapply(n1**2, dagger = True)

# Expectation values
expval_n_sqr_q = qapply(Dagger(sqv_ket)*n1_sqr*sqv_ket, dagger = True)
expval_n_sqr_q_tot = TensorProduct(1,expval_n_sqr_q,1)

# The conflict
result = simplify(tensor_product_simp(expval_n_sqr_q_tot)) == \
    tensor_product_simp(expval_n_sqr_q_tot)
from sympy import * 
display(result) # [Out]: False

