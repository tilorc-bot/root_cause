# 18178: Support for cannonical commutation relations and eigenvalues for quantum operators

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18178](https://github.com/sympy/sympy/issues/18178) |
| **State** | open |
| **Labels** | `physics.quantum` |
| **Opened** | 2019-12-30 |
| **Updated** | 2024-10-30 |

## Body

In Quantum Mechanics one often defines operators in terms of commutators between them and their actions on kets. For example, a linear oscilator could be defined as:
```python
n hbar O = symbols('n hbar Omega')
a = Operator('a')
ad = a.adjoint()
H = hbar * O * ( ad * a + 1/2 )

ccr = Eq( Commutator(a, ad), 1 )
down = Eq( a * Ket(n), sqrt(n) * Ket(n-1) )
up = Eq( ad * Ket(n), sqrt(n+1) * Ket(n+1) )
```

But right now the only way to make use of these equations is using `subs`, often iteratively, carefully and tediously. It would be much better if sympy supported simplifications specifically designed to make use of these equations.

I made a naïve implementation of the two algorithms in a [gist](https://gist.github.com/m93a/ff5abdd93a558f9e7c91c154179d06fc/), they are used like this:
```
expr = (a + ad)**3
expr.expand().apply_ccr(ccr)
# => 3 a⁺ + 3 a⁺ a² + 3 a⁺² a + a⁺³ + 3 a + a³

expr = a * H * ad * Ket(n)
expr.apply_operator(up, down, energy)
# => Ωℏn^2 |n⟩ + 2.5Ωℏn |n⟩ + 1.5Ωℏ |n⟩
```
But I'm not sure if there aren't better ways to make use of existing sympy simplification tools.
