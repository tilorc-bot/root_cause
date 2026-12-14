# 28154: Add a theory solver for Equality with Uninterpreted Functions (EUF)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28154](https://github.com/sympy/sympy/issues/28154) |
| **State** | open |
| **Labels** | `assumptions`, `logic`, `logic.algorithms` |
| **Opened** | 2025-06-16 |
| **Updated** | 2025-08-21 |

## Body


## What is EUF and why would it be useful?

EUF would allow us to support queries like the following (which currently give None):

```python
ask(Q.prime(x), Q.prime(y) & Q.eq(x, y)) 
ask(Q.prime(x), Q.prime(z) & Q.eq(z, y) & Q.eq(y, x)) 
```

Also, we want to support cases like this:

```python
ask(Q.prime(f(x)), Q.prime(f(y)) & Q.eq(x, y)) 
```

The basic idea is that EUF allows for reasoning with the substitution property of equality. In other words, it allows for inferences of the form:
- If $x = y$, then $f(x) = f(y)$

In the context of SymPy's assumption system this matters because it would allow us to handle queries like:
```python
ask(Q.prime(x), Q.prime(y) & Q.eq(x, y)) 
```

To make these types of inferences it uses the union find algorithm. In practice there are many ways to implement EUF (e.g. this[^3] paper seems to provide an improvement on the EUF algorithm used in this[^2] one). Z3 seems to use CDCL(T) instead of DPLL(T) so I'm not sure its EUF theory solver can be used for DPLL(T)[^1].

As far as I'm aware, EUF theory solvers all rely on the union find algorithm. This algorithm is used to efficiently maintain equivalence classes for symbols and expressions. Once it builds up its data structures, the operation of checking if two expressions are equal takes constant time. 

Here is another paper with a more detailed explanation on the congruence closure algorithm[^4].



## Implementing a EUF theory and integrating it into SymPy

The EUF solver should mirror the structure of [lra_theory.py](https://github.com/sympy/sympy/blob/master/sympy/logic/algorithms/lra_theory.py). In particular, it should implement:
- `assert_lit`
- `check`

---

Less technical article from a course that I linked in another issue:
- [A Theory Solver for Equality with Uninterpreted Functions](https://users.aalto.fi/~tjunttil/2020-DP-AUT/notes-smt/euf_solver.html)


More technical reading:
[^1]: [Z3 internals](https://z3prover.github.io/papers/z3internals.html#sec-equality-and-uninterpreted-functions)
[^2]: [DPLL(T : Fast Decision Procedures](https://www.cs.upc.edu/~oliveras/dpllt.pdf)
[^3]: [Fast congruence closure and extensions](https://www.sciencedirect.com/science/article/pii/S0890540106001581?)
[^4]: [Congruence Closure with Integer Offsets](https://www.cs.upc.edu/~oliveras/lpar03.pdf)
