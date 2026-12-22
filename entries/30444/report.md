`Integral(q, ...)` with a `Quaternion` `q` is evaluated on construction because `Integral.__new__` returns whatever the integrand's `_eval_Integral` hook returns, and `Quaternion._eval_Integral` calls the evaluating `Quaternion.integrate`. Both failing checks (indefinite and definite) have this one cause.

## What goes wrong

`Integral` is documented as "Represents unevaluated integral". On master (3de2294ddc), `Integral(Quaternion(x, x**2, sin(x), 1), x)` gives `x**2/2 + x**3/3*i + (-cos(x))*j + x*k`: a `Quaternion` that contains no `Integral`. The values are correct. What is lost is the unevaluated form.

## Where

`Integral.__new__` in `sympy/integrals/integrals.py` (lines 262-265) hands over to the integrand before it builds any `Integral` object:

```python
#This will help other classes define their own definitions
#of behaviour with Integral.
if hasattr(function, '_eval_Integral'):
    return function._eval_Integral(*symbols, **assumptions)
```

So the hook runs on construction, not in `doit()`, and its result is returned unchecked. Nothing states that it must be unevaluated.

`Quaternion._eval_Integral` in `sympy/algebras/quaternion.py` (lines 746-747) evaluates:

```python
def _eval_Integral(self, *args) -> Quaternion:
    return self.integrate(*args)
```

`Quaternion.integrate` (line 1185) calls the function `integrate` on each of the four components, and `integrate` calls `Integral.doit`.

The hook in `sympy/vector/basisdependent.py` (lines 121-124) uses the class `Integral` instead, which is why the vector controls pass:

```python
integral_components = [Integral(v, *symbols, **assumptions) * k
                       for k, v in self.components.items()]
```

The hook was named `_eval_Integral` in 5b09216430 (2014), in the constructor and the vector class. The quaternion version has called `self.integrate` since the class was added in 3344420c1d (2017).

## How I know

Each experiment was run on this commit. Those that alter code did so at run time or in a throwaway copy.

1. **Call stack.** At the first `Integral.doit` during `Integral(q, x)`, the stack is `Integral.__new__` (integrals.py:265) > `Quaternion._eval_Integral` (quaternion.py:747) > `Quaternion.integrate` (:1185) > `integrate` (integrals.py:1813). Constructing `Integral(v, x)` for the vector makes no `Integral.doit` call.
2. **Only the quaternion hook changed**, to apply the class `Integral` to each component. All five checks in `repro.py` pass, `.doit()` and `integrate(q, (x, 0, 1))` still give the right values, and `test_quaternion.py` and `test_vector.py` pass as before (45 passed, 1 xfailed, 2 deselected). This shows that the evaluation comes from the hook's body.
3. **Quaternion hook deleted.** `Integral(q, x)` is then a real `Integral` object, so nothing else in the constructor evaluates it. But `doit()` and `integrate()` then return it unevaluated: the hook is the only route by which these two integrate this quaternion.
4. **A test class whose hook returns a marker symbol.** `Integral(M(x), x)` returns that symbol, which confirms that the constructor passes on any result.

## Side effects of the same dispatch

These are not in the checks, because the issue does not report them.

- `integrate(v, (x, 0, 1))` for the vector returns unevaluated component integrals. `integrate` builds `Integral(...)` first and calls `doit()` only on the result itself or on its direct arguments, where these are `Integral` objects; in the `VectorAdd` that the vector hook returns, the integrals are one level deeper. This is the opposite symptom: the constructor's early return is involved, but the quaternion hook is not.
- `Integral(q, x, commutative=True)` raises `TypeError`, because the constructor forwards keywords and the quaternion hook accepts none.

## Not part of this cause

The lowercase `_eval_integral` methods of `Integral` and `Piecewise`, which the issue also discusses, are not in the call path from the constructor to the quaternion hook. They are used later, inside `doit()`. `Integral` of the `Piecewise` I tried stays unevaluated.

## Related issues

I list no candidates: I found no other issue that reports an integral evaluated on construction through this hook. Considered and rejected:

- **#23624** (better APIs for extending `integrate()`), the closest. It names `_eval_Integral` and `Quaternion._eval_Integral`, and says the hook bypasses `integrate`. Its complaints are that the hook gets unparsed limits, applies only to a top-level integrand and is undocumented. It does not report the early evaluation, and experiment 2 leaves all its complaints standing.
- **#15956** (`integrate(Integral(y), (x, 0, 1))` forces the inner integral). This comes from the merging of nested integrals, and a member there calls it intended. No hook is involved, and its output is the same with the change of experiment 2.
- **#10567** (`Integral(v, t).doit()` differs from `integrate(v, t)`). The `v` is a `Matrix` that was treated as polynomial coefficients. It gives the right result on master.
- **#15218** (`Eq.integrate` left unevaluated). The opposite symptom, for `Eq`; it evaluates on master.
- **#25825** (`Integral` rejects `evaluate=False`). About a missing keyword, not about evaluation.
- **#9984** (`Integral(f(x), f(x))` fails). The hook appears only as context in the traceback; the error came from processing the limits.
- **#4986** (symbolic equations). A comment says that passing through `_eval_Integral` "always seems to force evaluation". That concerns the commenter's own equation class and is not a report about SymPy's quaternions.
- **#3534** (`integrate(..., evaluate=False)` evaluates). An old report about the function `integrate`, not the constructor.

## What I did not check

- I searched the local tracker copy by text: `_eval_Integral`, quaternion together with integration, `sympy.vector` together with integration, and issue titles about integrals and evaluation. I read the plausible matches, not every hit. I did not go through pull requests systematically, nor the discussions or the mpmath tracker. Pull requests linked to this issue are blank in the copy.
- I did not run older SymPy releases; the history above is from `git log`.
- I ran only the two test files named above, not the full suite.
- I did not look for hooks in third-party classes. Within `sympy/`, only the vector base class and `Quaternion` define `_eval_Integral`.
