# 26322: Error in measure_partial After Gate Application on Symbolic Quantum State

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26322](https://github.com/sympy/sympy/issues/26322) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-03-07 |
| **Updated** | 2025-01-15 |

## Body

**Environment**: Google Colab

**SymPy Version**: 1.12

**Description**:
Applying a quantum gate ( I tested H, X, Y, Z, CNOT) to a symbolic quantum state created with TensorProduct, followed by an attempt to perform a partial measurement with `measure_partial`, leads to an error. This issue is not observed when the gate is omitted

**Code to Reproduce**:
```python
from sympy import symbols
from sympy.physics.quantum import TensorProduct
from sympy.physics.quantum.gate import H
from sympy.physics.quantum.qubit import Qubit, measure_partial

# Setup symbolic quantum state of |phi>|000>.
n_qubits = 3
a, b = symbols('a b', complex=True)
phi = a * Qubit('0') + b * Qubit('1')
current_state = TensorProduct(phi, Qubit('0'*(n_qubits-1)))

# Applying a quantum gate (e.g., H) triggers an error upon measuring.
current_state = H(0)*current_state

# Attempt to measure any of the qubits.
measure_partial(current_state, [0])
```

**Expected Behavior**:
The script should execute without errors, performing a partial measurement on the quantum state regardless of the preceding gate application.

**Actual Behavior**:
An error is thrown during the measure_partial operation following the application of any quantum gate to the symbolic quantum state.

```
---------------------------------------------------------------------------
QuantumError                              Traceback (most recent call last)
[<ipython-input-178-a7bbd121082f>](https://localhost:8080/#) in <cell line: 16>()
     14 
     15 # Attempt to measure any of the qubits.
---> 16 measure_partial(current_state, [0])

6 frames
[/usr/local/lib/python3.10/dist-packages/sympy/physics/quantum/qubit.py](https://localhost:8080/#) in measure_partial(qubit, bits, format, normalize)
    630         [(sqrt(2)*|00>/2 + sqrt(2)*|10>/2, 1/2), (sqrt(2)*|01>/2 + sqrt(2)*|11>/2, 1/2)]
    631     """
--> 632     m = qubit_to_matrix(qubit, format)
    633 
    634     if isinstance(bits, (SYMPY_INTS, Integer)):

[/usr/local/lib/python3.10/dist-packages/sympy/physics/quantum/qubit.py](https://localhost:8080/#) in qubit_to_matrix(qubit, format)
    530     for ``represent(qubit)``.
    531     """
--> 532     return represent(qubit, format=format)
    533 
    534 

[/usr/local/lib/python3.10/dist-packages/sympy/physics/quantum/represent.py](https://localhost:8080/#) in represent(expr, **options)
    233             options["unities"].append(options["index"])
    234 
--> 235         next_arg = represent(arg, **options)
    236         if format == 'numpy' and isinstance(next_arg, np.ndarray):
    237             # Must use np.matmult to "matrix multiply" two np.ndarray

[/usr/local/lib/python3.10/dist-packages/sympy/physics/quantum/represent.py](https://localhost:8080/#) in represent(expr, **options)
    148             options['basis'] = temp_basis
    149         try:
--> 150             return expr._represent(**options)
    151         except NotImplementedError as strerr:
    152             #If no _represent_FOO method exists, map to the

[/usr/local/lib/python3.10/dist-packages/sympy/physics/quantum/qexpr.py](https://localhost:8080/#) in _represent(self, basis, **options)
    359         """
    360         if basis is None:
--> 361             result = self._represent_default_basis(**options)
    362         else:
    363             result = dispatch_method(self, '_represent', basis, **options)

[/usr/local/lib/python3.10/dist-packages/sympy/physics/quantum/gate.py](https://localhost:8080/#) in _represent_default_basis(self, **options)
    259 
    260     def _represent_default_basis(self, **options):
--> 261         return self._represent_ZGate(None, **options)
    262 
    263     def _represent_ZGate(self, basis, **options):

[/usr/local/lib/python3.10/dist-packages/sympy/physics/quantum/gate.py](https://localhost:8080/#) in _represent_ZGate(self, basis, **options)
    265         nqubits = options.get('nqubits', 0)
    266         if nqubits == 0:
--> 267             raise QuantumError(
    268                 'The number of qubits must be given as nqubits.')
    269 

QuantumError: The number of qubits must be given as nqubits.
```

