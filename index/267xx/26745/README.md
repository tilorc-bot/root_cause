# 26745: SymPy pauli algebra should simplify terms if labels are in a different order?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26745](https://github.com/sympy/sympy/issues/26745) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-06-27 |
| **Updated** | 2025-01-08 |

## Body

The evaluate_pauli_product function in the [Pauli Algebra](https://docs.sympy.org/latest/modules/physics/paulialgebra.html) module doesn't simplify by combining terms which have the the same "label" values specified in a different order. If I'm understanding correctly that Pauli symbols with different labels effectively describe tensor products that commute, does it make sense for the simplification to be made?

Background is that I'm trying to model how qubit observables are changed by a quantum CNOT gate. Perhaps I should look more closely at the quantum SymPy module, but I'd like to check my understanding of the more general Pauli Algebra module as well.

```
from sympy import eye
from sympy.physics.paulialgebra import Pauli, evaluate_pauli_product
from sympy.physics.matrices import msigma
from sympy.physics.quantum import TensorProduct

# Simplifies because both terms have the "a then b" ordering
display(evaluate_pauli_product(
    (Pauli(1, label = "a") * Pauli(3, label = "b")) +
    (Pauli(1, label = "a") * Pauli(3, label = "b"))
))

# Doesn't simplify because the different ordering of a and b in the terms
# but probably should?
display(evaluate_pauli_product(
    (Pauli(1, label = "a") * Pauli(3, label = "b")) +
    (Pauli(3, label = "b") * Pauli(1, label = "a"))
))

# Matrix representations as a tensor product of a and b
display(
    TensorProduct(msigma(1), msigma(3)) + TensorProduct(msigma(1), msigma(3))
)
display(
    TensorProduct(msigma(1), eye(2)) * TensorProduct(eye(2), msigma(3)) +
    TensorProduct(msigma(1), eye(2)) * TensorProduct(eye(2), msigma(3))
)
```

<img width="207" alt="Results from SymPy" src="https://github.com/sympy/sympy/assets/1673471/390769d7-4414-4688-b31a-043fc71f068f">

Similarly, this code suggests that grouping and perhaps ordering by label within terms helps to reach the correct simplification:

```
# The first and last terms multiply together to become the identity matrix
display(
    TensorProduct(eye(2), msigma(1)) *
    TensorProduct(msigma(1), eye(2)) *
    TensorProduct(eye(2), msigma(1))
)
display(
    TensorProduct(msigma(1), eye(2))
)
# Should simplify to just Pauli(1, label="c") but doesn't due to label ordering
display(
    Pauli(1, label="t") *
    Pauli(1, label="c") *
    Pauli(1, label="t")
)
```

I've previously posted this at https://stackoverflow.com/questions/78637697/sympy-pauli-algebra-should-simplify-terms-if-labels-are-in-a-different-order but I'll probably just close the question on stackoverflow.
