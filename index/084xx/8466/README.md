# 8466: Poly subs is very slow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8466](https://github.com/sympy/sympy/issues/8466) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2014-11-17 |
| **Updated** | 2017-04-04 |

## Body

Perhaps something can be done to speed up substition into Polys. Consider

``` python
p = x**3 + x**2*y - 2*x - 3
P = Poly(p, x)
z = -S(3)/2 - 7*I/2
i = S('''
1/2 - (6 + (-3/2 - 7*I/2)**2)/(3*(-54 - 63*I/2 + (-3/2 - 7*I/2)**3 +
sqrt((-108 - 63*I + 2*(-3/2 - 7*I/2)**3)**2 - 4*(6 + (-3/2 -
7*I/2)**2)**3)/2)**(1/3)) - (-54 - 63*I/2 + (-3/2 - 7*I/2)**3 +
sqrt((-108 - 63*I + 2*(-3/2 - 7*I/2)**3)**2 - 4*(6 + (-3/2 -
7*I/2)**2)**3)/2)**(1/3)/3 + 7*I/6''')
t=time();ok=p.subs({y: z, x: i}).expand();time()-t
0.96600008010864258
t=time();ok=P.subs({y: z, x: i});time()-t
7.2869999408721924
```

