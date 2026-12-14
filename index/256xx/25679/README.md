# 25679: hypersimp does not work correctly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25679](https://github.com/sympy/sympy/issues/25679) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2023-09-13 |
| **Updated** | 2023-09-13 |

## Body

Hi,

The function [hypersimp(f,k)](https://docs.sympy.org/latest/modules/simplify/simplify.html#sympy.simplify.simplify.hypersimp) does not work on the following example with sympy 1.12

Set g = (1/2\*\*n)\* binomial(n,k) - (1/2\*\*(n-1))\* binomial(n-1,k). The result of hypersimp(g,n) is None. 

Setting g' = gammasimp(g) and then performing hypersimp(g',n) returns the correct result

In a virtual environment I added gammasimp into the body of the hypersimp function and that fixed the issue. Although, I do not know how this affects benchmarks

Best,
Vatsa
