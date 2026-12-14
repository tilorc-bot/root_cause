# 10541: Slow antiderivative of sinc(x)**2

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10541](https://github.com/sympy/sympy/issues/10541) |
| **State** | open |
| **Labels** | `Performance`, `integrals` |
| **Opened** | 2016-02-06 |
| **Updated** | 2021-09-09 |

## Body

The following throws and error and hangs on my machine:

www.sympygamma.com/input/?i=integrate(sin(pi*x)**2%2Fx**2%2C+x)

whereas

http://www.wolframalpha.com/input/?i=Integrate[Sin[x]%C2%B2%2Fx%C2%B2,+x]

works.

**Update:** It seems to be working on master but it takes a while.

