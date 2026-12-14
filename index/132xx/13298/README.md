# 13298: <Expr>.is_positive can fail with InconsistentAssumptions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13298](https://github.com/sympy/sympy/issues/13298) |
| **State** | open |
| **Labels** | `assumptions`, `core`, `floats` |
| **Opened** | 2017-09-11 |
| **Updated** | 2017-09-14 |

## Body

Consider `z = (cbrt(3) + 3**(S(5)/6)*I)**6*LambertW(1) + 1`, a real, positive number.  Sympy sometimes concludes `.is_positive` is True and simulateously False.

To reproduce, run this a few times (doesn't fail every time):
`python3 -c "from sympy import *; z = (cbrt(3) + 3**(S(5)/6)*I)**6*LambertW(1) + 1; print(z.is_positive)"`

````
Traceback (most recent call last):
  File "/usr/lib/python3.6/site-packages/sympy/core/assumptions.py", line 243, in getit
    return self._assumptions[fact]
KeyError: 'positive'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "/usr/lib/python3.6/site-packages/sympy/core/assumptions.py", line 247, in getit
    return _ask(fact, self)
  File "/usr/lib/python3.6/site-packages/sympy/core/assumptions.py", line 292, in _ask
    assumptions.deduce_all_facts(((fact, a),))
  File "/usr/lib/python3.6/site-packages/sympy/core/facts.py", line 524, in deduce_all_facts
    if not self._tell(k, v) or v is None:
  File "/usr/lib/python3.6/site-packages/sympy/core/facts.py", line 495, in _tell
    raise InconsistentAssumptions(self, k, v)
sympy.core.facts.InconsistentAssumptions: {
	commutative: True,
	complex: True,
	composite: False,
	even: False,
	hermitian: True,
	imaginary: False,
	integer: False,
	negative: False,
	noninteger: True,
	nonnegative: True,
	nonpositive: False,
	nonzero: True,
	odd: False,
	positive: True,
	prime: False,
	real: True,
	zero: False}, positive=False
````
Note it is both positive and not positive...

The key feature that leads to this seems to be this expression:
````
>>> a = (cbrt(3) + 3**(S(5)/6)*I)**6
>>> simplify(a)
576
````
(in fact with `...**3` it is -24; gives similar results but is a little harder to reproduce.)

- - - - - -
Here's some debugging:

First, evalf of `a` in any precision has a small imaginary component:
````
>>> a.evalf()
576.0 + 0.e-19*I
>>> a.evalf(32)
576.0 + 0.e-37*I
>>> a.evalf(64)
576.0 + 0.e-68*I
````

Eventually, I tracked the problem to Expr._eval_is_positive:
````
n, i = self.evalf(2).as_real_imag()
  ---- 8< ----
if n._prec != 1 and i._prec != 1:
    b  return bool(not i and n > 0)
````
This sort of thing is fine for `a` above (which does indeed have `i._prec == 1`).
**But it seems fragile!**  Are we really promising that `.evalf(2)` on any real expression will give either (a) no imaginary part or (b) an imaginary part which prec 1?
If that ever fails, the expression can return False from `is_positve` and `is_negative` (latter uses essentially the same code).

Indeed, this bug is a counterexample.  Supposing `a` is multiplied by some number that is not a Number such as `LambertW(1)`.  We have:
````
>>> n, i = (a*LambertW(1)).evalf(2).as_real_imag()
(3.3e+2, 1.7e-9)
>>> n._prec
10
>>> i._prec   # not 1
10
````
(Full bug with the InconsistentAssumptions exception happens on `a*LambertW(1) + 1`: the`Add` takes this code path.)

I think this is related to SymPy taking the maximal prec when multiplying two Floats.  
