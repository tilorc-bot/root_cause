# 26202: Support complex infinite region and open/closed boundary for `count_roots`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26202](https://github.com/sympy/sympy/issues/26202) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2024-02-09 |
| **Updated** | 2024-02-10 |

## Body

In the discussions of https://github.com/sympy/sympy/issues/26162, we had suggested to use `Poly.count_roots`,
however, it has some problems

- `Poly.count_roots` with complex region, like $\Re(z) < 0$ is not possible because `Poly.count_roots(inf=-oo-oo*I, sup=oo*I)` just throws errors due to some bad argument sanitizing.
- Also, `Poly.count_roots` includes roots of all rectangular boundaries, and I think that getting rid of them, are a bit involved or very difficult for some cases unless the function itself supports an option to include/exclude some boundaries or not. We exactly need $\Re(z) < 0$, not $\Re(z) \le 0$

However, I think that we may need some extra work of it

https://github.com/sympy/sympy/blob/6b9b614695dbde0419c28e837742f01d8f84f526/sympy/polys/rootisolation.py#L1276-L1300

- The internal implementation of `dup_count_complex_roots` may need extra work, to support infinity bounds like `inf=(-oo, 0)`, `sup=(0, oo)`
- The `exclude` parameter should be discovered and document. I think that it looks like implementing the fine grained exclusion of roots of north, south, east, and west boundaries, however, I'm not really sure about it

I'm rather open to an idea to use distinguised function, like `Poly.count_real_roots` and `Poly.count_complex_roots` than overloading `Poly.count_roots` because it seems like the overloading to support more features like infinite complex regions, is complicated and messy (as far as I attempted before)
