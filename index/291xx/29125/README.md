# 29125: primepi algorithm

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29125](https://github.com/sympy/sympy/issues/29125) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-02-08 |
| **Updated** | 2026-02-11 |

## Body

https://docs.sympy.org/latest/modules/ntheory.html#sympy.ntheory.generate.primepi

Is the algorithm given here less efficient than the standard Meissel-type algorithms? Here is an overview https://sweet.ua.pt/tos/bib/5.4.pdf

Using $a = \pi(\sqrt x)$, (Lehmer uses $a = \pi(\sqrt[4] x)$ and the methods in the paper use $a = \pi(\sqrt[3] x)$)

$$\pi(x) = \phi(x,a) - a + 1$$

where $\phi(x,a)$ counts how many numbers up to $x$ have no prime factor $\le p_a$. That differs from the sympy one which uses $\phi(i,j)$ that sieves out primes $\le j$.

Then the recurrence is 

$$\phi(x,a) = \phi(x, a-1) + \phi(x/p_a, a-1)$$

However, this does require computing the primes up to $\sqrt x$ and precomputing $\phi(x,c)$ for very small $c$.

I implemented the much more complicated version at https://github.com/jxu/primecount which is unnecessary for this library
