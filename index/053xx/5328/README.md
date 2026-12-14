# 5328: Get Gates working with TensorProduct's of Qubit states

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5328](https://github.com/sympy/sympy/issues/5328) |
| **State** | open |
| **Labels** | `imported`, `physics.quantum` |
| **Opened** | 2011-03-25 |
| **Updated** | 2026-01-04 |

## Body

```
Currently, the following type of thing does not work:

CNOT(0,1)*TensorProduct(Qubit(0),Qubit(1))

To get this to work, we need to implement Gate._apply_operator_TensorProduct.  I have a start on this here for single qubit gates: https://github.com/ellisonbg/sympy/tree/tensorproduct But additional work needs to be done for the single qubit gates as well as multiple qubit gates.  Special care must be taken to properly treat the order of the qubits (ordered from R to L) when determining which qubits the gate applies to.
```

Original issue for #5328: http://code.google.com/p/sympy/issues/detail?id=2229
Original author: https://code.google.com/u/110706953761515533762/
Original owner: https://code.google.com/u/110706953761515533762/

