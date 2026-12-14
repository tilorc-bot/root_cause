# 22018: Proper support for Nand, Nor, and Xnor

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22018](https://github.com/sympy/sympy/issues/22018) |
| **State** | open |
| **Labels** | `logic` |
| **Opened** | 2021-09-04 |
| **Updated** | 2021-12-13 |

## Body

Right now `Nand`, `Nor`, and `Xnor` are rewritten as `Not(And(...))` and so on. This is useful it one considers that most of the simplifications etc only support `And`, `Or`, and `Xor`. However, from a circuit perspective it is typically better to expression the boolean expressions (or rather realize the circuit) using `Nand` and `Nor` (not so much `Xnor`). Hence, it would be better if `Nand` and `Nor` developed into a proper class with its own methods and the possibility to rewrite to different forms.

A foundation here are the https://en.wikipedia.org/wiki/De_Morgan%27s_laws which can be used to transform any sum of products (dnf/or of ands) expression into a nand of nands and any product of sums (cnf/and of ors) into a nor of nor. Hence, there should be easy support to perform at least these transformations.
