# 8436: Answer is complex

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8436](https://github.com/sympy/sympy/issues/8436) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2014-11-12 |
| **Updated** | 2014-11-13 |

## Body

I tried to integrate and get a complex answer:

> > > simplify(integrate(D \* D / (D *\* 2 + x *\* 2), x))

ⅈ⋅D⋅(-log(-ⅈ⋅D + x) + log(ⅈ⋅D + x))
───────────────────────────────────
                 2

In the other hand, wolfram answers  D.atan(x/D)

