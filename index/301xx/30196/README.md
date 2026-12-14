# 30196: FiniteExtension doesn't implement Ring and RingExtension, and it should implement field ops if it's actually a field

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30196](https://github.com/sympy/sympy/issues/30196) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-08-02 |
| **Updated** | 2026-08-02 |

## Body

Hi, while messing around with FiniteExtension, i noticed it's missing things gcd(ex), lcm, div, rem, revert... even when we know the extension is a field (e.g. if the poly is irreducible). It's also missing RingExtension stuff too. There's also cases where it'll assume an extension is a field even when it's not:

```python
from sympy import *
from sympy.polys.agca.extensions import FiniteExtension
x = symbols("x")
K = FiniteExtension(Poly(x**2 - 1, x, domain=QQ))
a = K(x - 1)
b = K(x + 1)

assert K.is_Field  
assert a*b == K.zero 
assert K.is_unit(a) 
assert K.one % a == K.zero
K.one / a     # raises ZeroDivisionError
```

I've made a (codex assisted) PR here: https://github.com/sympy/sympy/pull/30194 with more details.
