# 18693: Primitive polynomial over Galois fields.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18693](https://github.com/sympy/sympy/issues/18693) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-02-20 |
| **Updated** | 2020-06-22 |

## Body

Before any proper work is done for finite field over `p**n`, I couldn't find any work done for primitive polynomial in `galoistools`.
But I think that it should be done first, because I guess the only computationally constructive way to develop an arithmetic over finite field is by finding a primitive polynomial.

```python3
from sympy.polys.galoistools import gf_irreducible_p, gf_trunc, gf_rem, gf_degree

def gf_primitive_p(f, p, K):
    if not gf_irreducible_p(f, p, K):
        return False

    f = gf_trunc(f, p)
    n = gf_degree(f)
    for l in range(n, p**n-1):
        c = [1] + [0]*(l-1) + [p-1]
        rem = gf_rem(c, f, p, K)
        if not rem:
            return False
    return True
```

I could only find one improvement over the naive algorithm in 
https://www.researchgate.net/publication/4137376_Fast_identification_of_primitive_polynomials_over_Galois_fields_results_from_a_course_project
as I had followed the references in MATLAB
So that can be used instead of this naive construction.

I would also expect this to be a public method of `Poly`, but since `is_primitive` is conflicting, I guess a different name should be used.
I just wonder if this can be a valid addition to `galoistools`.
