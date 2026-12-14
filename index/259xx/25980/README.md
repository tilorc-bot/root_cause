# 25980: Problems in the implementation of Density matrix.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25980](https://github.com/sympy/sympy/issues/25980) |
| **State** | open |
| **Labels** | `physics.quantum` |
| **Opened** | 2023-12-12 |
| **Updated** | 2024-10-30 |

## Body

In `Density.doit()` there is a mistake for the `_generate_outer_prod()` method when returning `return Mul(*c_part1)*Mul(*c_part2) * op`. The commutative part 2 should be the complex conjugate, so the return should be `return Mul(*c_part1)*conjugate(Mul(*c_part2))*op`.

Example:
```py
c = sp.Matrix(sp.symbols("c_:2:2", complex=True, real=False)).reshape(2, 2)
state = sum([el * Qubit(f"{bin(count)[2:].zfill(2)}") for count, el in enumerate(c)])
```
$$c_{00}\ket{00} + c_{01}\ket{01} + c_{10}\ket{10} + c_{11}\ket{11}$$

What should be the density matrix:
```py
rho = state * q.Dagger(state)
q.represent(rho)
```
$$\\left[\\begin{matrix}c_{00} \\overline{c_{00}} & c_{00} \\overline{c_{01}} & c_{00} \\overline{c_{10}} & c_{00} \\overline{c_{11}}\\\\c_{01} \\overline{c_{00}} & c_{01} \\overline{c_{01}} & c_{01} \\overline{c_{10}} & c_{01} \\overline{c_{11}}\\\\c_{10} \\overline{c_{00}} & c_{10} \\overline{c_{01}} & c_{10} \\overline{c_{10}} & c_{10} \\overline{c_{11}}\\\\c_{11} \\overline{c_{00}} & c_{11} \\overline{c_{01}} & c_{11} \\overline{c_{10}} & c_{11} \\overline{c_{11}}\\end{matrix}\\right]$$

What the density matrix is using the `Density` class:
```py
q.represent(Density([state, 1]))
```
$$\\left[\\begin{matrix}c_{00}^{2} & c_{00} c_{01} & c_{00} c_{10} & c_{00} c_{11}\\\\c_{00} c_{01} & c_{01}^{2} & c_{01} c_{10} & c_{01} c_{11}\\\\c_{00} c_{10} & c_{01} c_{10} & c_{10}^{2} & c_{10} c_{11}\\\\c_{00} c_{11} & c_{01} c_{11} & c_{10} c_{11} & c_{11}^{2}\\end{matrix}\\right]$$

