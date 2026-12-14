# 30593: Sum((-1)**k * binomial(n, k), (k, 0, n)) returns 0 unconditionally — wrong at n=0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30593](https://github.com/sympy/sympy/issues/30593) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-09-26 |
| **Updated** | 2026-09-26 |

## Body

Heyy
I was stress-testing some Gosper-summable closed forms against brute force (been in gosper.py a lot for a Karr's algorithm module I'm working on) and found this:

```python
from sympy import symbols, Sum, binomial

n, k = symbols('n k', integer=True, nonnegative=True)
Sum((-1)**k * binomial(n, k), (k, 0, n)).doit()
```

Always returns 0. Correct for n >= 1, but at n=0 the sum is just (-1)**0 * binomial(0,0) = 1, so this is wrong. Checked against a plain loop to be sure:

```python
[sum((-1)**kk * binomial(nn, kk) for kk in range(nn+1)) for nn in range(4)]
# [1, 0, 0, 0]
```

so n=0 is just getting lost somewhere.

Dug into it a bit. In gosper_term, for this f you get A(k)=k-n, B(k)=k, C(k)=1, and it solves for the degree-0 certificate coefficient from -n*c0 - 1 = 0, giving c0 = -1/n. That's a straight division by n with no check for n=0 -- and at n=0 the equation has no solution at all (it's 0*c0 = 1), but it divides anyway. Then g(k) = -k/n gets evaluated at k=0 and just simplifies to -0/n -> 0 instead of showing up as 0/0, so the whole n=0 pole gets erased before it cn be caught.

Pretty similar in spirit to #23156 -- a Gosper closed form silently wrong at one boundary value czz something treated as nonzero during solving can actually be zero.

sympy 1.14.0
