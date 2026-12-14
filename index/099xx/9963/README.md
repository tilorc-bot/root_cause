# 9963: sympy.polys.polyoptions.Options does not sympify gens

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9963](https://github.com/sympy/sympy/issues/9963) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2015-10-05 |
| **Updated** | 2025-03-07 |

## Body

``` Python
import sympy
from symengine import *
x,y,z=symbols("x y z")
sympy.poly(x**2, x)
---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
<ipython-input-3-b6d269a1c98d> in <module>()
      2 from symengine import *
      3 x,y,z=symbols("x y z")
----> 4 sympy.poly(x**2, x)

/home/isuru/.local/lib/python2.7/site-packages/sympy/polys/polytools.pyc in poly(expr, *gens, **args)
   6816         args['expand'] = False
   6817 
-> 6818     opt = options.build_options(gens, args)
   6819 
   6820     return _poly(expr, opt)

/home/isuru/.local/lib/python2.7/site-packages/sympy/polys/polyoptions.pyc in build_options(gens, args)
    718 
    719     if len(args) != 1 or 'opt' not in args or gens:
--> 720         return Options(gens, args)
    721     else:
    722         return args['opt']

/home/isuru/.local/lib/python2.7/site-packages/sympy/polys/polyoptions.pyc in __init__(self, gens, args, flags, strict)
    151                     self[option] = cls.preprocess(value)
    152 
--> 153         preprocess_options(args)
    154 
    155         for key, value in dict(defaults).items():

/home/isuru/.local/lib/python2.7/site-packages/sympy/polys/polyoptions.pyc in preprocess_options(args)
    149 
    150                 if value is not None:
--> 151                     self[option] = cls.preprocess(value)
    152 
    153         preprocess_options(args)

/home/isuru/.local/lib/python2.7/site-packages/sympy/polys/polyoptions.pyc in preprocess(cls, gens)
    289         elif has_dups(gens):
    290             raise GeneratorsError("duplicated generators: %s" % str(gens))
--> 291         elif any(gen.is_commutative is False for gen in gens):
    292             raise GeneratorsError("non-commutative generators: %s" % str(gens))
    293 

/home/isuru/.local/lib/python2.7/site-packages/sympy/polys/polyoptions.pyc in <genexpr>((gen,))
    289         elif has_dups(gens):
    290             raise GeneratorsError("duplicated generators: %s" % str(gens))
--> 291         elif any(gen.is_commutative is False for gen in gens):
    292             raise GeneratorsError("non-commutative generators: %s" % str(gens))
    293 

AttributeError: 'symengine.lib.symengine_wrapper.Symbol' object has no attribute 'is_commutative'
```

