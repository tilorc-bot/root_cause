When Z3 cannot be imported, `satisfiable()` replaces an explicit `algorithm="z3"` with `"dpll2"` without telling the caller, and runs DPLL2 with its arithmetic theory switched off. DPLL2 then sees `Q.gt(x, 0)` and `Q.lt(x, 0)` as two unrelated propositions and correctly reports that both can be true, which is the wrong answer to the arithmetic question that was asked.

The one failing check, `z3 requested but missing, x > 0 & x < 0`, has this single cause.

## Where

`satisfiable` in `sympy/logic/inference.py`, lines 97-100 on `3de2294ddc`:

```python
    if algorithm=="z3":
        z3 = import_module('z3')
        if z3 is None:
            algorithm = "dpll2"
```

and then lines 105-107:

```python
    elif algorithm == "dpll2":
        from sympy.logic.algorithms.dpll2 import dpll_satisfiable
        return dpll_satisfiable(expr, all_models, use_lra_theory=use_lra_theory)
```

`use_lra_theory` is always `False` on this path: it defaults to `False`, and `satisfiable` raises `ValueError` earlier if it is set together with `algorithm="z3"`. In `dpll2.dpll_satisfiable` that means no `LRASolver` is built (`lra = None`), so nothing relates the predicates to each other.

Two nearby pieces of code behave differently when the package is missing:

- `z3_satisfiable` in `sympy/logic/algorithms/z3_wrapper.py` has its own test, `raise ImportError("z3 is not installed")`. The fallback in the dispatcher means `satisfiable` never reaches it.
- For an explicit `algorithm="pycosat"`, the same function raises `ImportError("pycosat module is not present")` (lines 86-87). It falls back only when `algorithm` is `None`.

The fallback came in with commit `70e528084a` ("Clean up code", August 2023), part of #25436, which added the backend. Before that commit the development branch had `raise Exception("Z3 is not installed.")` in this function. The new block has the same form as the `minisat22` block above it, added in `2e4d43d8a6` (2021). For purely propositional input the substitution does not change whether the answer is SAT or UNSAT. It does for the arithmetic predicates that only the Z3 backend interprets.

## How I know

All runs had `z3` blocked by `sys.modules["z3"] = None`; it is not installed here either.

| Experiment | Result |
|---|---|
| Wrapped both backends to log calls, then ran the issue's expression with `algorithm="z3"` | Only `dpll2` is called, with `use_lra_theory=False`; it returns the contradictory model. `z3_satisfiable` is not called |
| Same, but made the dispatcher's `import_module` return a dummy object, so only the fallback is bypassed | `z3_satisfiable` is called and raises `ImportError: z3 is not installed` |
| Deleted lines 97-100 in `/opt/sympy` and ran `repro.py` | The failing check passes, and both controls still pass. Restoring the file brings the failure back |
| Printed the `EncodedCNF` of the expression | Clauses `[{1}, {2}]`, encoding `{Q.lt(x, 0): 1, Q.gt(x, 0): 2}`: nothing in the clauses links 1 and 2 |
| Gave that encoding to `dpll2.dpll_satisfiable` directly | A model without the theory; `False` with `use_lra_theory=True` |

The second and third rows show that the substitution is what makes the check fail. The last two show why the substituted solver gives this particular answer, and that DPLL2 itself is not at fault: it was asked a propositional question.

## Related issues

Listed as a candidate:

- **#31291**, item L6 only: `minimal=True` is dropped when `algorithm="minisat22"` is requested without pysat. This is the neighbouring block, lines 92-95, with the same silent change to `dpll2`. I ran its second formula with pysat blocked and got the non-minimal model `{A: True, B: True, C: True}`. It is a separate branch, so removing the Z3 block alone does not affect it. L6 also reports that `minimal` is ignored by the other backends, which is a different cause.

Considered and rejected:

- **#29851** (`z3_satisfiable` gives a wrong answer): Z3 was installed and ran; the fault was a one-way implication in the encoding, since fixed.
- **#30719** (centralise `EncodedCNF` and result conventions): linked from this issue, but it is about the clause format and return values, not a missing solver.
- **#30714** (`dpll2` returns `{True: False}`): a Boolean constant treated as a symbol; no solver substitution.
- **#30150** (`AssertionError` for `Q.ne`): `LRASolver` does not accept `Q.ne`; it needs `use_lra_theory=True`, which this path never sets.
- **#28246** (improve the `satisfiable` API for theories): a design request about how to select theories. It does not mention a missing Z3.
- **#26320** (`algorithm="z3"` returned `True` instead of a model): the return value with Z3 present.
- **#31291**, item L5 (`all_models` ignored by some backends): happens inside backends that did run.
- **#9728** (add pycosat as an optional dependency): a feature request; its backend raises when requested explicitly and missing.

I found no other issue reporting the Z3 fallback.

**How I searched:** a script listed every SymPy issue whose text mentions `satisfiable(`, z3, minisat/pysat, pycosat, `use_lra_theory` or `lra_satask`, and every issue with a title about silent behaviour, fallbacks or missing optional packages. I chose from those lists by title and read the closest ones, not all of them.

**Not searched:** the mpmath tracker, and issues that describe the problem without any of those words. I did not go through pull requests for candidates. The file of #30730, the closed pull request for this issue, is empty in the tracker copy, so I have not seen its review.

## What I did not check

- Anything with Z3 installed, including the issue's statement that the answer is then `False`. Z3 is not available here.
- Whether the fallback was a deliberate decision. The code is explicit, but I found no discussion of it in the text of #25436 or a maintainer ruling elsewhere.
- Predicates and expressions other than the issue's example.
