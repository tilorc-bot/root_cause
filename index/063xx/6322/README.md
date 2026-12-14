# 6322: degree((x+1)**10000) takes too long

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6322](https://github.com/sympy/sympy/issues/6322) |
| **State** | open |
| **Labels** | `imported`, `polys` |
| **Opened** | 2012-04-14 |
| **Updated** | 2026-12-12 |

## Body

degree() should be able to return almost instantly, but something like degree((x+1)**10000) takes forever to run, because it expands the polynomial first.  The function should be rewritten to compute the degree recursively, without unnecessary expansion (similar to ode_order).

Other polys functions, like LC, could do the same.  Actually, making LC work this way would be nice for getting degree() to work, because then you could avoid expansion even on an Add (otherwise, you have to, in case of cancelation).

Original issue for #6322: http://code.google.com/p/sympy/issues/detail?id=3223
Original author: https://code.google.com/u/asmeurer@gmail.com/

#### See Also
See also #6322 (and @cheatiiit routine there), #7236 , #12998, #29051, #29478, #30645, #30751

Zhang, W. (2026, February 7). Polynomial identity testing and Schwartz-Zippel lemma. [https://zwyhahaha.github.io/2026/02/07/PIT/](https://zwyhahaha.github.io/2026/02/07/PIT/?utm_source=chatgpt.com)

Gonnet, G. H. (1984). Determining equivalence of expressions in random polynomial time. In Proceedings of the Sixteenth Annual ACM Symposium on Theory of Computing (pp. 334–341). Association for Computing Machinery. https://doi.org/10.1145/800057.808698

PIT (polynomial identity testing) is closely related to the degree problem because, for an arbitrarily represented polynomial expression, determining its degree requires knowing which apparent high-degree terms cancel identically and which powers actually survive.

#### Updates

`degree` is now much more strict about `gen` and doesn't allow much ambiguity about the generator so we don't, for the gen=0 case, have to use a Poly to find what the generator will be.  The decomposition that `Poly` uses is mostly abstracted to `sympy.core.exprtools._decompose_exprs` which will return a list of bases (gens) identified in an expression.

`leadterm` does simplification that poly does not do so unless the expression has some strict form to it then *in general* determining the surviving largest power depends on showing whether a constant is zero or not...and that's a famously difficult problem
```python
>>> t = cos(y)**2+sin(y)**2-1
>>> symbolic_zero = cos(y)**2+sin(y)**2-1
>>> eq=symbolic_zero*x**2 + x
>>> Poly(eq,x).degree()
2
>>> eq.subs(x,1/x).leadterm(x)
(1, -1)
```
It seems like for non-strict forms one should get a piecewise, e.g. 
```python
t = cos(y)**2+sin(y)**2-1
degree(t*x**2 + x-1,x) -> Piecewise((2, Ne(t,0)), (1, True))
```
A discussion of lazy generation of the degree and coefficients [here](https://github.com/sympy/sympy/discussions/30659) -- that is a robust solution to the problem but it is non-trivial. More compact approaches which received objections on architectural grounds are at #29478 and #30751. 

For anyone investigating this, here is a sampling of expressions that should be tested/benchmarked. In each case we are looking for the degree of `x`

| Expression | What it tests |
|---|---|
| `x**2 + 2*x + 1` | Overhead on trivial input |
| `sum(x**i for i in range(n))` | Already-expanded polynomial |
| `(x + 1)**n` | Avoidance of expansion |
| `((x + 1)**n + 1)**n` | Nested powers |
| `(1 + x**100)**n` | Sparse exponent support |
| `(y + 1)**n*(x + 1)**n` | Independent symbolic coefficients |
| `((y + 1)**n - y**n)*x + 1` | Nonzero coefficient determination |
| `((y + 1)**2 - y**2 - 2*y - 1)*x**n + x` | Hidden zero coefficient |
| `(x + 1)**n - x**n` | First-order cancellation |
| `(x + 1)**n - (x - 1)**n` | Competing polynomial powers (even `n`) |
| `(x + 1)**n - x**n - n*x**(n-1)` | Second-order cancellation |
| `(x + 1)**n + (x - 1)**n - 2*x**n` | Second-order cancellation between powers (even `n`) |
|`(x + 1)**n - sum(binomial(n, k)*x**k for k in range(n + 1))` | Complete cancellation and zero-equivalence testing |
| `x**m` with `m` a nonnegative integer symbol | Symbolic exponent handling |

Suggested benchmark parameters: `n = 2, 10, 100, 1000`, with a timeout for expensive cases.

Report:

- Correctness of degree and leading coefficient.
- Runtime on uncomplicated input.
- Median speedup.
- Worst slowdown.
- Number of timeouts.
- Implementation and test line counts.
