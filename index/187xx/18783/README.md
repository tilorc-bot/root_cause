# 18783: ratsimpmodprime fails with ImaginaryUnit

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18783](https://github.com/sympy/sympy/issues/18783) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-03-05 |
| **Updated** | 2020-03-07 |

## Body

I guess there's a bug in the algorithm somehow. These work:
```julia
In [178]: ratsimpmodprime(I*z, [Poly(z**2 - 1, z)])                                                                                                           
Out[178]: ⅈ⋅z

In [179]: ratsimpmodprime(x*z, [Poly(z**2 - 1, z)])                                                                                                           
Out[179]: x⋅z
```
But this fails:
```julia
In [177]: ratsimpmodprime(I*x*z, [Poly(z**2 - 1, z)])                                                                                                         
---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
<ipython-input-177-0457b2512186> in <module>
----> 1 ratsimpmodprime(I*x*z, [Poly(z**2 - 1, z)])

~/current/sympy/sympy/sympy/simplify/ratsimp.py in ratsimpmodprime(expr, G, *gens, **args)
    201         return (num/denom).cancel()
    202 
--> 203     c, d, allsol = _ratsimpmodprime(
    204         Poly(num, opt.gens, domain=opt.domain), Poly(denom, opt.gens, domain=opt.domain), [])
    205     if not quick and allsol:

~/current/sympy/sympy/sympy/simplify/ratsimp.py in _ratsimpmodprime(a, b, allsol, N, D)
    188 
    189         if steps > 0:
--> 190             c, d, allsol = _ratsimpmodprime(c, d, allsol, N, D - steps)
    191             c, d, allsol = _ratsimpmodprime(c, d, allsol, N - steps, D)
    192 

~/current/sympy/sympy/sympy/simplify/ratsimp.py in _ratsimpmodprime(a, b, allsol, N, D)
    175                 d = Poly(d, opt.gens)
    176                 if d == 0:
--> 177                     raise ValueError('Ideal not prime?')
    178 
    179                 allsol.append((c_hat, d_hat, S, Cs + Ds))

ValueError: Ideal not prime?
> /Users/enojb/current/sympy/sympy/sympy/simplify/ratsimp.py(177)_ratsimpmodprime()
    175                 d = Poly(d, opt.gens)
    176                 if d == 0:
--> 177                     raise ValueError('Ideal not prime?')
    178 
    179                 allsol.append((c_hat, d_hat, S, Cs + Ds))
```
