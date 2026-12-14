# 14612: Wrong combsimp simplifications

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14612](https://github.com/sympy/sympy/issues/14612) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2018-04-07 |
| **Updated** | 2020-04-22 |

## Body

The current definition of binomials implemented in SymPy does not satisfy the symmetry identity `binomial(n, k) = binomial(n, n - k)` for any `n` and `k` (for example with `n = k = -1` is not true), so the following result of combsimp is wrong:
``` python
>>> n,k = symbols("n k")
>>> combsimp(binomial(n,k)-binomial(n,n-k))
0
```
This error is difficult to solve without implementing the definition of binomial proposed in issue #14577, since the error comes from the following rewrite that happens in combsimp:
``` python
>>> n,k = symbols("n k")
>>> (binomial(n,k)-binomial(n,n-k)).rewrite(gamma)
0
```
*Similar problem*
The current definition of binomials implemented in SymPy does not satisfy the following identity `rf(n,k) = gamma(k+1) * binomial(n+k-1,k)` for any `n` and `k` (for example with `n = 1, k = -1` is not true), so the following result of combsimp is wrong:
``` python
>>> n,k = symbols("n k")
>>> combsimp(rf(n,k) - gamma(k+1) * binomial(n+k-1,k))
0
```
Again, this error is difficult to solve without implementing the definition of binomial proposed in issue #14577, since the error comes from the following rewrite that happens in combsimp:
``` python
>>> n,k = symbols("n k")
>>> (rf(n,k) - gamma(k+1) * binomial(n+k-1,k)).rewrite(gamma)
0
```
This issue depends on the decision taken in issue #14577.
