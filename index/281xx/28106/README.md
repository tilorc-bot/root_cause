# 28106: FLINT-Backed Sparse Polynomials and Polynomial Rings over ZZ and QQ

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28106](https://github.com/sympy/sympy/issues/28106) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-06-01 |
| **Updated** | 2025-07-04 |

## Body

As of now, the _computational algebra subsystem_ in `SymPy`, also known as the `polys` module, has a pure Python implementation for sparse polynomial rings and their elements (i.e., sparse polynomials). If you're curious, you can dive into the code in [sympy/polys/rings.py](https://github.com/sympy/sympy/blob/master/sympy/polys/rings.py).

The heart of `rings.py` lies in two main classes, and the structure is pretty intuitive. One is the Multivariate Distributed Polynomial Ring class (`PolyRing`), and the other is the class that represents elements of such rings, `PolyElement`.

While these Python-based implementations work well for many cases, they can become a bottleneck for performance-heavy operations like GCD computation, factorization, and others. Since `polys` constitutes the core of `SymPy`, these slowdowns ripple across the entire library.

To address this, the long-term goal has been to either replace (or more realistically, complement) the pure Python code with faster, C-backed implementations. That’s where `FLINT` and `python-flint` come in. `FLINT` is a high-performance C library that already includes efficient implementations of many key polynomial operations. Even better, `python-flint`, the Python wrapper for `FLINT`, exposes classes like `fmpz_mpoly` and `fmpq_mpoly`, which are exactly what we are going to use. You can check out their docs here:

👉 [fmpz_mpoly](https://python-flint.readthedocs.io/en/latest/fmpz_mpoly.html#flint.fmpz_mpoly)
👉 [fmpq_mpoly](https://python-flint.readthedocs.io/en/latest/fmpq_mpoly.html#flint.fmpq_mpoly)

So, the next step is to use these to implement FLINT-backed versions of `PolyRing` and `PolyElement`. The idea is that, whenever a user has `flint` installed, these faster alternatives will automatically kick in for integer (`ZZ`) and rational (`QQ`) coefficient domains.

Concretely, this means introducing two new classes: `FlintPolyRing` and `FlintPolyElement`, mirroring the structure and interface of their pure Python counterparts.

I’ve worked a bit in this direction already, this is essentially Phase 1 of a broader initiative.

This issue is meant to serve as the central hub for discussing the implementation of FLINT-backed sparse polynomial rings and elements over `ZZ` and `QQ`. If you're interested, feel free to follow along with the conversation and any PRs linked here.

You can find more details about the project and work that entails here:
📄 [Project Proposal](https://drive.google.com/file/d/1KCJmx-uxM1QvxGpM9gCsw7RvQyW2MPQg/view?usp=sharing)

CC:
@oscarbenjamin
@Upabjojr
@asmeurer
