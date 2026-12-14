# 27073: Wrong simplification when dealing with sums, integrals and Euler's identity

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27073](https://github.com/sympy/sympy/issues/27073) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-09-17 |
| **Updated** | 2024-09-17 |

## Body

If I have an expression like this:
`rrr1 = sp.Sum(sp.Integral(exp(-I*pi*m*x/a)*exp(I*pi*x*n/a) * k, (x, -a, a)), (n, -sp.oo, sp.oo))`
where m, n are integers, x real, a a positive real, it simplifies to:
`print(simplify(rrr1))` ->
`I*a*k*Sum((-exp(I*pi*m)*exp(-I*pi*n) + exp(-I*pi*m)*exp(I*pi*n))/(m - n), (n, -oo, oo))/pi`
which creates a 0/0 undetermined expression under the sum for n = m.

If you drop the k factor, simplify() doesn't do anything:
`rrr1 = sp.Sum(sp.Integral(exp(-I*pi*m*x/a)*exp(I*pi*x*n/a), (x, -a, a)), (n, -sp.oo, sp.oo))`
`print(simplify(rrr1))`  ->
`Sum(Integral(exp(-I*pi*m*x/a)*exp(I*pi*x*n/a), (x, -a, a)), (n, -oo, oo))`

The actual result should be `2*a*k`: all m != n cases give 0 (as in the simplified result), and for n = m the exp()'s cancel out and you have `integral(k, (x, -a, a)) = 2 * a * k`.
