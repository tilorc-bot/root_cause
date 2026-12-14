# 17212: more erroneous printingMathML

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17212](https://github.com/sympy/sympy/issues/17212) |
| **State** | open |
| **Labels** | `printing.mathml` |
| **Opened** | 2019-07-17 |
| **Updated** | 2019-07-24 |

## Body

I am opening another issue, related to #17184


```
sympy.mathml(sympy.true)
>>> '<booleantrue/>'
sympy.mathml(sympy.false)
>>> '<booleanfalse/>'
```
whereas I would expect simply `'<true/>'` and `'<false/>'`


The same goes for logical operators. The mathml for sympy.And and sympy.Or is correct
```
sympy.mathml(sympy.And(x, y))
>>> '<apply><and/><ci>x</ci><ci>y</ci></apply>'
sympy.mathml(sympy.Or(x, y))
>>> '<apply><or/><ci>x</ci><ci>y</ci></apply>'
```

But the mathml for those that yielded a 'Not Iterable' error before, the mathml is incorrect:

```
sympy.mathml(sympy.Implies(x, y))
>>> '<implies><ci>x</ci><ci>y</ci></implies>'
sympy.mathml(sympy.Not(x))
>>> '<not><ci>x</ci></not>'
sympy.mathml(sympy.Xor(x, y))
>>> '<xor><ci>x</ci><ci>y</ci></xor>'
```

and what I believe to be correct:
```
>>> '<apply><implies/><ci>x</ci><ci>y</ci></apply>'
>>> '<apply><not/><ci>x</ci></apply>'
>>> '<apply><xor/><ci>x</ci><ci>y</ci></apply>'
```

That might also be related to the following error, though I decided not to dig this one out:

```
sympy.mathml(sympy.Piecewise( (0, x <- 1), (f, x <= 1), (g, True)))
>>> AttributeError: 'str' object has no attribute 'nodeType'
```


What's more, sympy functions are not properly translated to mathML

```
sympy.mathml(sympy.Function('f')(1/x))
>>> '<apply><f/><apply><power/><ci>x</ci><cn>-1</cn></apply></apply>'
```

and I believe it should be:
`>>> '<apply><ci>f</ci><apply><divide/><cn>1</cn><ci>x</ci></apply></apply>'`


and for sympy.Lambda:
```
sympy.mathml(sympy.Lambda(x, x + 1))
>>> '<lambda><tuple><ci>x</ci></tuple><apply><plus/><ci>x</ci><cn>1</cn></apply></lambda>'
```
expected:
`>>> '<lambda><bvar><ci>x</ci></bvar><apply><plus/><ci>x</ci><cn>1</cn></apply></lambda>'`




