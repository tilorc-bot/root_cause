# ImplicitRegion.regular_point indexes a generic alias

All three failures come from the second subscript on line 130 of
`sympy/vector/implicitregion.py`. In `ImplicitRegion.regular_point`, lines
129–132 read

```python
        if len(self.singular_points()) != 0:
            return list[self.singular_points()][0]

        raise NotImplementedError()
```

Here `list` is the built-in class. The first subscript makes a generic
alias with the entire set of points as its type argument. The alias has
no free type parameters, so Python rejects the further subscription
`[0]` with `TypeError`. No point is extracted.

## Evidence

I ran the unchanged `repro.py` under `sys.settrace` on CPython 3.13.18
with SymPy `3de2294ddc`. Each failing call followed lines 106, 108, 110,
112, 121, 129 and 130, then raised on line 130. Both calls to
`singular_points()` completed and returned equal SymPy `FiniteSet` values.

| Check | Degree | Points returned on lines 129 and 130 |
| --- | ---: | --- |
| `cusp regular_point` | 3 | `{(0, 0)}` |
| `translated cusp regular_point` | 3 | `{(2, 1)}` |
| `two nodes regular_point` | 4 | `{(0, 0), (1, 0)}` |

I captured each set `pts` from the second call. Substituting every point
into its equation gave zero. Evaluating `a = list[pts]` separately produced
a `types.GenericAlias` with `a.__origin__ is list`, `a.__args__[0] is pts`
and `a.__parameters__ == ()`. Evaluating `a[0]` alone reproduced the exact
exception in each case, including `list[{(0, 0)}] is not a generic class`
for the cusp.

The two-variable branch only handles `if self.degree == 2:` (line 112).
There is no axis search for these cubics or the quartic. Even the
translated cusp, with a regular intercept at `(3, 0)`, goes straight to
the fallback. The parabola returned `(0, 0)` on line 119 and the
three-variable surface returned `(-10, -10, 20)` on line 127. As a further
control, `y**2 - x**3 - 1` gave `EmptySet` on line 129 and reached
`NotImplementedError` on line 132. I did not test other Python versions
or non-finite singular sets.

## Related issues

I found no other issue with this cause. I searched both trackers' issue
and pull request text, including comments, for the class and method names,
spelling variants, the failing expression, the exception text, references
to #31154 and callers including `rational_parametrization`,
`parametric_region_list` and `vector_integrate`. The two direct matches
besides this issue, #31156 and #31278, are pull requests.

I traced the following examples on the same checkout.

* #20748 reported a doubled circle perimeter. Its `vector_integrate` call
  returned `6*pi` here. Point selection finished at line 119 with `(2, -2)`.
* #24190 reported stack overflow during integration. I ran only the
  ellipse conversion via `parametric_region_list`. It succeeded, with
  `(0, -3)` from line 119. The reported traceback reaches `heurisch`
  after conversion.
* #26860's disk inequality raised `PolynomialError` at the degree lookup
  in `rational_parametrization` (line 392), before `regular_point` ran.
  The equality case returned `(0, -2)` at line 119 and integrated to `4*pi`.

I screened the remaining matches by reading them. #24123 (flux),
#25408 (volume sign) and #31470 (orientation) use explicit
`ParametricRegion` inputs. #19320 discusses API design. #31275 uses
`ImplicitRegion` in Mathematica comparisons. I did not search separate
discussion threads, inspect attachments or rerun historical versions.
