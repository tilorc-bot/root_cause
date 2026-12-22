# Flux orientation with dependent bounds

All four failures come from the surface branch of `ParametricIntegral.__new__` in
`sympy/vector/integrals.py`. It uses the order of **iterated integration** to
form the surface normal. When a bound forces the reverse of the declared
parameter order, the tangents enter the cross product in reverse order.
The flux integrand already has the opposite sign when it reaches `integrate`.

## Where the order changes

At SymPy commit `3de2294ddce7`, `vector_integrate` delegates a single
`ParametricRegion` directly to `ParametricIntegral` (lines 191–193). The
region preserves the order of the supplied parameters
(`sympy/vector/parametricregion.py`, `ParametricRegion.__new__`, lines 62–76).
In `sympy/vector/integrals.py`, `ParametricIntegral._bounds_case` examines
the atoms of both endpoints of each interval (lines 122–134).

```python
            lower_p = lower_p.atoms()
            upper_p = upper_p.atoms()
            E.extend((p, q) for q in V if p != q and
                     (lower_p.issuperset({q}) or upper_p.issuperset({q})))

        if not E:
            return parameters
        else:
            return topological_sort((V, E), key=default_sort_key)
```

An edge `(y, x)` means that a bound on `y` contains `x`. Integrating
`y` first keeps `x` available to evaluate that bound. With two parameters
this edge forces the order `(y, x)` for either declaration. The sort gives
a valid nesting of the integrals.

The surface branch uses that same pair twice. First it chooses the
tangents and projects the field onto their cross product (lines 84–94).

```python
        elif parametricregion.dimensions == 2:
            u, v = cls._bounds_case(parametricregion.parameters, parametricregion.limits)

            r_u = diff(r, u)
            r_v = diff(r, v)
            normal_vector = simplify(r_u.cross(r_v))

            if isinstance(parametricfield, Vector):
                integrand = parametricfield.dot(normal_vector)
            else:
                integrand = parametricfield*normal_vector.magnitude()
```

Then it looks up the corresponding bounds and evaluates the integral
(lines 98–101).

```python
            lower_u, upper_u = parametricregion.limits[u][0], parametricregion.limits[u][1]
            lower_v, upper_v = parametricregion.limits[v][0], parametricregion.limits[v][1]

            result = integrate(integrand, (u, lower_u, upper_u), (v, lower_v, upper_v))
```

On the plane, the declared order `(x, y)` gives **i × j = k**. For
`y <= 1 - x` the code computes **j × i = −k**. Reversing the declaration
leaves the edge and both tangents in the same order. This explains why
the two fluxes agree even though the orientation convention in #19320
and PR #20044 gives opposite signs.

## Experiments

I ran the unchanged `repro.py` against `/opt/sympy-git` with a Python trace
on the two methods above and a wrapper that logged the arguments to
`integrate` before forwarding them. The trace recorded the declared order,
dependency edges, returned order, tangents and normal. Each failing case
had one edge, equal to the pair in the third column. Normals below are
unnormalized and expressed in the Cartesian basis.

| Failing check | Declared | Inner, outer | Observed normal | Integrand | Result | Expected |
|---|---|---|---|---|---|---|
| `triangle y bound xy` | x, y | y, x | (0, 0, −1) | −1 | −1/2 | 1/2 |
| `triangle x bound yx` | y, x | x, y | (0, 0, 1) | 1 | 1/2 | −1/2 |
| `tilted lower bound xy` | x, y | y, x | (1, 2, −1) | 1 | 1/2 | −1/2 |
| `triangle1 xy` | x, y | y, x | (0, 0, −1) | 15.6 y | 520 | −520 |

For each row, the check with the opposite declaration reached the same
normal and integral and passed. On the tilted plane the lower bound
`y >= x` put `(0, 1, 2)` before `(1, 0, 1)`. On the large triangle the
substituted field was still `-15.6*y*C.k` before the dot product. This
accounts for the equal fluxes asserted in
`sympy/vector/tests/test_integrals.py`, lines 46–48.

The square had no edges and returned 1 and −1. Both scalar area checks
used the magnitude of the normal and returned 1/2. The tetrahedron took
the volume branch with determinant 1 and gave 1/6.

I isolated the cross product by temporarily wrapping `Vector.cross` in
memory. For calls directly from this constructor, I exchanged its two
operands only when the traced pair differed from the declared pair.
The bounds, integration order and field were unchanged. All four failing
results became the expected values in the table. The wrapper also
reversed one scalar check's normal without changing its area. All 13
checks passed in this experiment.

As a separate control on unmodified master I mapped the unit square to
the same unit right triangle by `(x, y*(1-x))`. The upward area vector is
`(1-x)*C.k` and both limits are independent. Integrating `C.k` returned
1/2 for `(x, y)` and −1/2 for `(y, x)`.

I did not test cyclic bounds, partially bounded regions, curved surfaces
or earlier releases.

## Related issues

I found no other report of the same failing surface calculation. I
searched the local SymPy and mpmath issue bodies and comments for
`vector_integrate`, `ParametricRegion`, `ParametricIntegral`,
`_bounds_case`, vector integration source and test paths, and terms
including flux, surface integrals, orientation and dependent bounds.

The closest cases use the volume branch of the same constructor
(`sympy/vector/integrals.py`, lines 104–106).

```python
            variables = cls._bounds_case(parametricregion.parameters, parametricregion.limits)
            coeff = Matrix(parametricregion.definition).jacobian(variables).det()
            integrand = simplify(parametricfield*coeff)
```

- **#25408.** I ran the reported example using `C.base_scalars()`. The
  trace showed no dependency edges and the order stayed `(C.z, C.y, C.x)`.
  The signed determinant was −1. The constructor integrated `-2*C.x` to
  −9, while direct integration of `2*C.x` gave 9. No order change occurred.
- **#31275, V310 and V311.** I reproduced −256π/15 for the sphere in V310
  with no edges and determinant `-r**2*sin(phi)`. For V311, I ran both
  regions from `test_parametric_volumeintegrals` with fields 1 and `2*C.x`.
  Both used `(z, y, x)` and returned −6 and −9. I repeated the integrations
  with the same nested bounds and computed the determinant in each
  declared order. For `region_under_plane1` it changed from −1 to +1,
  giving 6 and 9. For `region_under_plane2` it stayed −1, giving −6 and −9.
  The first region shows an analogous loss of orientation. I excluded it
  because the shared helper produced a valid integration order in both
  cases and the sign came from a separate Jacobian calculation. Neither
  volume example executes the faulty surface cross product.
- **#24123 and #20748.** I ran the circle examples and traced both to
  the one-parameter curve branch. The vector line integral in #24123
  gave 0 and the scalar perimeter in #20748 gave 6π.
- **#24190 and #26860.** The traceback in #24190 shows a stack failure
  during one-parameter ellipse integration. I did not rerun that crash.
  I reproduced the `PolynomialError` in #26860 during implicit-region
  parametrization, before `ParametricIntegral` was called.
- **#19320** discusses the orientation convention without reporting this
  failure. **#12775** asks about surface integration in a comment.
  **#27094** concerns vector conjugation and only links to the integral
  tests. **#31605** addresses #31470 itself and is a pull request.

I did not search external mailing lists, linked attachments or unmirrored
review comments. The text search could miss examples described only
through images or different terminology.
