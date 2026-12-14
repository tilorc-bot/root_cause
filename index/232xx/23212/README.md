# 23212: QuantumError: The number of qubits 2 is too small for the gate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23212](https://github.com/sympy/sympy/issues/23212) |
| **State** | open |
| **Labels** | `physics.quantum` |
| **Opened** | 2022-03-05 |
| **Updated** | 2022-03-06 |

## Body

Hello,
The exception is raised while executing `represent` in the following code snippet: 
```
from sympy import Matrix, symbols, sqrt, init_printing
from sympy import * 
import sympy 
from sympy.physics.quantum import TensorProduct
init_printing(use_latex=True)
from sympy.physics.quantum.circuitplot import circuit_plot
from sympy.physics.quantum.qubit import Qubit, measure_all
from sympy.physics.quantum.gate import I, X, Y, Z, H, S, T,CNOT
from sympy.physics.quantum.qubit import *
from sympy.physics.quantum import represent


U_FINAL=CNOT(0,1)*(TensorProduct(Z(2),H(2))*CNOT(1,0)*(TensorProduct(H(2),I)))
print (U_FINAL)
represent(U_FINAL,nqubits=2)
```

The circuit is:
<img width="180" alt="image" src="https://user-images.githubusercontent.com/91342039/156896177-6d33cf53-62b1-4eeb-9524-aa1e7a846615.png">

Also, when I plot the circuit I get a different result than intended:
`circuit_plot(U_FINAL, nqubits=2);`
<img width="144" alt="image" src="https://user-images.githubusercontent.com/91342039/156896697-9f7f0740-eea6-4fac-a0fc-371b0c8290df.png">


Thanks, 

