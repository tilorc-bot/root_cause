# 22149: Implementation : Sympy should be supporting these basic Summation (Convergence /Divergence) properties

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22149](https://github.com/sympy/sympy/issues/22149) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2021-09-24 |
| **Updated** | 2021-10-04 |

## Body

Sympy doesn't support some basic summation properties related to convergence/divergence .
1) Adding/Subtracting a finite sum or a convergent series to another convergent series gives a convergent series .
2) Multiplying a constant with a convergent series converges and Multiplying a divergent series with a non zero constant diverges.
3) Adding/Subtracting of a convergent and a divergent series is always divergent .
4) Nothing can be said about addition/subtraction of a divergent and another divergent series .(May be we can return none)
5) Cauchy Product of 2 series ( both should be convergent and any one can be absolutely convergent) will always be absolutely convergent (Mertens' Theorem) . Nothing can be said if both the series are conditionally convergent or both are divergent .

Obviously if the limits are same the series can be represented under 1 sum .eg `Sum((1/(n**2) + 1/(3**n) , (n , 1, oo))` but I got to know of this while I wanted to figure out convergence of a Sum which had 2 series inside it with different limits . (The sum could then be split into individual series and these properties should be applied.)
I've shown a simple example below but anything of this sort doesn't function as of now .

![image](https://user-images.githubusercontent.com/87052487/134628858-d20b571c-9c1a-42bb-a4e7-95dc97710f37.png)











