# 27096: cancel result is not canonical for equivalent expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27096](https://github.com/sympy/sympy/issues/27096) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2024-09-20 |
| **Updated** | 2024-10-03 |

## Body

```python
p, q = Poly(x**2/4 - 1), Poly(x/2 - 1)
e1 = (p/q).as_expr()
case1 = p.cancel(q); case1
(1/2, Poly(x + 2, x, domain='QQ'), Poly(1, x, domain='QQ'))

p, q = [Poly(i) for i in (p/q).as_expr().as_numer_denom()]
e2 = (p/q).as_expr()
assert p.as_expr() == 2*x**2 - 8
assert q.as_expr() == 4*x - 8
case2 = p.cancel(q); case2
(1, Poly(x + 2, x, domain='ZZ'), Poly(2, x, domain='ZZ'))

>>> e1==e2  # ok
False
>>> e1.equals(e2) # they are the same
True
>>> case1==case2 # they cancel differently
False
```

In #27122 the expressions are the same, now, with 1/2 being identified as the content but the domain being different. I think that is ok since the domain out is the same as the input domain.

