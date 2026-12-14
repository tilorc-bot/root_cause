# 27010: Sum with index upper limit 0 always errors out

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27010](https://github.com/sympy/sympy/issues/27010) |
| **State** | open |
| **Labels** | `assumptions`, `concrete` |
| **Opened** | 2024-08-28 |
| **Updated** | 2024-08-28 |

## Body

The following code example results in an error on the `.doit()` line for sums:

```python
from sympy import *
k = symbols('k', real=True, positive=True)
f = Sum(1, (k, 0, 0))
f.doit()
```

Note that the sum is trivial. I've found that simply having an upper limit of 0 is enough to trigger the `InconsistentAssumptions` exception.

These work: `Sum(1, (k, -1, 1))`, `Sum(1, (k, 0, 1)`
These do not work: `Sum(1, (k, -1, 0))`

I don't see any reason why it shouldn't work so I'm guessing an oversight, but I don't have the sympy-knowhow to fix it...

```
---------------------------------------------------------------------------
InconsistentAssumptions                   Traceback (most recent call last)
Cell In[14], line 4
      2 k = symbols('k', real=True, positive=True)
      3 f = Sum(1, (k, 0, 0))
----> 4 f.doit()

File ~\AppData\Roaming\Python\Python39\site-packages\sympy\concrete\summations.py:221, in Sum.doit(self, **hints)
    219 reps = {}
    220 for xab in self.limits:
--> 221     d = _dummy_with_inherited_properties_concrete(xab)
    222     if d:
    223         reps[xab[0]] = d

File ~\AppData\Roaming\Python\Python39\site-packages\sympy\concrete\summations.py:1646, in _dummy_with_inherited_properties_concrete(limits)
   1644 if assumptions_to_add:
   1645     assumptions_to_keep.update(assumptions_to_add)
-> 1646     return Dummy('d', **assumptions_to_keep)

File ~\AppData\Roaming\Python\Python39\site-packages\sympy\core\symbol.py:492, in Dummy.__new__(cls, name, dummy_index, **assumptions)
    489     Dummy._count += 1
    491 cls._sanitize(assumptions, cls)
--> 492 obj = Symbol.__xnew__(cls, name, **assumptions)
    494 obj.dummy_index = dummy_index
    496 return obj

File ~\AppData\Roaming\Python\Python39\site-packages\sympy\core\symbol.py:349, in Symbol.__xnew__(cls, name, **assumptions)
    346 # The only assumption that is assumed by default is comutative=True:
    347 assumptions.setdefault('commutative', True)
--> 349 assumptions_kb = StdFactKB(assumptions)
    350 assumptions0 = dict(assumptions_kb)
    352 obj = Expr.__new__(cls)

File ~\AppData\Roaming\Python\Python39\site-packages\sympy\core\assumptions.py:479, in StdFactKB.__init__(self, facts)
    477     self._generator = facts.generator
    478 if facts:
--> 479     self.deduce_all_facts(facts)

File ~\AppData\Roaming\Python\Python39\site-packages\sympy\core\facts.py:620, in FactKB.deduce_all_facts(self, facts)
    618 # --- alpha chains ---
    619 for k, v in facts:
--> 620     if not self._tell(k, v) or v is None:
    621         continue
    623     # lookup routing tables

File ~\AppData\Roaming\Python\Python39\site-packages\sympy\core\facts.py:591, in FactKB._tell(self, k, v)
    589         return False
    590     else:
--> 591         raise InconsistentAssumptions(self, k, v)
    592 else:
    593     self[k] = v

InconsistentAssumptions: {
	commutative: True,
	complex: True,
	extended_negative: False,
	extended_nonnegative: True,
	extended_nonpositive: False,
	extended_nonzero: True,
	extended_positive: True,
	extended_real: True,
	finite: True,
	hermitian: True,
	imaginary: False,
	infinite: False,
	negative: False,
	nonnegative: True,
	nonpositive: False,
	nonzero: True,
	positive: True,
	real: True,
	zero: False}, extended_nonpositive=True
```
