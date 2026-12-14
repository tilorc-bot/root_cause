# 30444: Inconsistency with _eval_{iI}ntegral methods

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30444](https://github.com/sympy/sympy/issues/30444) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `integrals` |
| **Opened** | 2026-09-08 |
| **Updated** | 2026-09-09 |

## Body

There are two methods defined that the `Integral` object makes use of.

The first is `_eval_Integral` (capitalized). This gets called immediately in the `Integral` constructor if it is defined and the result is returned. It is currently defined on quaternions and vector objects:

```py
>>> Integral(Quaternion(x, x**2, sin(x), 1), x)
x**2/2 + x**3/3*i + (-cos(x))*j + x*k
>>> Integral(Quaternion(x, x**2, sin(x), 1), (x, 0, 1))
1/2 + 1/3*i + (1 - cos(1))*j + 1*k
```

```py
>>> Integral(x*N.i + x**2*N.j + y*N.k, (x, 0, 1))
(Integral(x, (x, 0, 1)))*N.i + (Integral(x**2, (x, 0, 1)))*N.j + (Integral(y, (x, 0, 1)))*N.k
>>> Integral(x*N.i + x**2*N.j + y*N.k, (x, 0, 1))
(Integral(x, (x, 0, 1)))*N.i + (Integral(x**2, (x, 0, 1)))*N.j + (Integral(y, (x, 0, 1)))*N.k
>>> _.doit()
1/2*N.i + 1/3*N.j + y*N.k
```

(note also the inconsistency here: Quaternion evaluates the quaternion whereas vector just distributes the integral over an Add)

The second is `_eval_integral`. This has two definitions:

**`Integral._eval_integral`** This is where all the actual logic for integration is defined. The full signature of the function is `Integral._eval_integral(self, f, x, meijerg=None, risch=None, manual=None, heurisch=None, conds='piecewise', final=None)`. It has all the logic that dispatches between the different integrators. Importantly, this method **evaluates the current integral object**.

**`Piecewise._eval_integral`** This method computes the integral of the given Piecewise. This method gets called in a special block in `Integral._eval_integral`: https://github.com/sympy/sympy/blob/3cbbd286f761fce70f38a94d982b6f485cfd4fd3/sympy/integrals/integrals.py#L558-L561

So a few things. Firstly, I don't think any method should cause Integral to evaluate unconditionally. Whatever method gets defined on Quaternion or Vector should evaluate only when `doit()` is called (or equivalently, `integrate()`). Secondly, there are two very similar sounding method names. We should only have one. Thirdly, the `_eval_integral` method is not very consistent. On `Piecewise`, it computes `Integral(Piecewise(...)))`, but on `Integral` itself, it just amounts to `doit()`. 

So I think we should:

- Remove `_eval_integral` (lowercase). It is not a publicly dispatched method, and its current usage is confusing.
- Make `_eval_Integral` the official way to dispatch integrate on objects. 
- Only evaluate `_eval_Integral` on `doit()`.
- Fix `_eval_Integral` to do proper recursion in cases like vector.
- Piecewise._eval_integral` should be changed to `Piecewise._eval_Integral`. If it is implemented correctly there shouldn't be any special case code for it.
- `Integral._eval_integral` should be named something else. IMO this logic should just be in `doit()`, although it's confusing because [`Integral.doit` itself](https://github.com/sympy/sympy/blob/3cbbd286f761fce70f38a94d982b6f485cfd4fd3/sympy/integrals/integrals.py#L389) also has a lot of logic, so maybe it should instead be a separate `Integral.dispatch` or something. 
- What prompted this: we do actually need a separate `Integral._eval_Integral`, which evaluates `Integral(Integral(...))`. 
