# 8810: Poly keyword `composite` is ignored when instantiating from Poly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8810](https://github.com/sympy/sympy/issues/8810) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2015-01-12 |
| **Updated** | 2019-03-22 |

## Body

Although Poly will modify the domain 

```
>>> Poly(x+a)
Poly(x + a, x, a, domain='ZZ')
>>> Poly(_,x)
Poly(x + a, x, domain='ZZ[a]')
>>> Poly(_,x,domain=EX)
Poly(x + a, x, domain='EX')
```

it doesn't respond to the keyword `composite`:

```
>>> e = y**3 + y**2*sqrt(x) + y + x
>>> p = Poly(e, y); p
Poly(y**3 + sqrt(x)*y**2 + y + x, y, domain='EX')
>>> c = Poly(e, y, composite=True); c
Poly(y**3 + sqrt(x)*y**2 + y + x, y, domain='ZZ[x,sqrt(x)]')
>>> Poly(p, y, composite=True)
Poly(y**3 + sqrt(x)*y**2 + y + x, y, domain='EX')  <----------- should look like previous
>>> _.domain.is_Composite
False
```

This has implications when solving for the roots of the Poly:

```
>>> roots(Poly(y**3 + y**2*sqrt(x) + y + x,y))
{}
>>> len(roots(Poly(y**3 + y**2*sqrt(x) + y + x,y,composite=True)))
3
>>> roots(Poly(y**3 + y**2*sqrt(x) + y + x,y),composite=True)
{}  <--- should have obtained 3 roots but the `composite` keyword was ignored since the arg was a Poly
```

I believe this should be fixed in the `_from_poly` routine by modifying the block

```
        if 'domain' in opt and domain:
            rep = rep.set_domain(domain)
        elif field is True:
            rep = rep.to_field()
```

to include the appropriate call that will update the poly with a composite domain. It will take some research to see what that call should be.

