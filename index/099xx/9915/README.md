# 9915: comments on the function prem(f, g, x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9915](https://github.com/sympy/sympy/issues/9915) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2015-09-14 |
| **Updated** | 2019-03-20 |

## Body

Sympy users should be EXPLITILY warned that the function prem(f, g, x) can be safely used ONLY in the computation of the subresultant prs of two polynomials and NOWHERE ELSE. 

Instead, the function remZ(f, g, x) should be used, which premultiplies the divident times the ABSOLUTE value of the leading coefficient of the divisor (raised of course, to the appropriate power).

To wit, for the famous Knuth polynomials of degree 8 and 6, using prem() computes the correct subresultant prs BUT it messes up the signs of the Euclidean prs --- as stated in our recent publications and in     http://planetmath.org/sturmstheorem  

Needless to say that prem() messes up the signs of the Sturm sequence as well.

The THEORETICAL JUSTIFICATION for the proposed change is a recent result (2015) by Akritas, Malaschonok and Vigklas stating that there is a 1-1 correspondence between subresultant prs's and Euclidean prs's!  

Since remZ() cannot be used in the Collins-Brown-Traub algorithm for the computation of the subresultant prs's, in the near future, my students and I are willing to incorporate in sympy some new functions that render prem() absolete.  

PLEASE advise if these changes are desirable.

