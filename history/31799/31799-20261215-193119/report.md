# Identity rotation produces an undefined axis

All four failures originate in `Quaternion.to_axis_angle` in
`sympy/algebras/quaternion.py` (lines 1256–1268 at `3de2294ddc`).
The method divides the vector part of a unit quaternion by its length even
when that length is zero.

```python
q = self
if q.a.is_negative:
    q = q * -1

q = q.normalize()
angle = trigsimp(2 * acos(q.a))

# Since quaternion is normalised, q.a is less than 1.
s = sqrt(1 - q.a*q.a)

x = trigsimp(q.b / s)
y = trigsimp(q.c / s)
z = trigsimp(q.d / s)
```

The strict inequality in the comment fails at the identity. For a real
unit quaternion, `1 - a**2 = b**2 + c**2 + d**2` can be zero. At
`(1, 0, 0, 0)`, the angle is correctly `2*acos(1) = 0`, but the vector
part has no direction to recover. Each component calculation evaluates
SymPy's exact `0/0`, producing `nan`.

## Experimental evidence

I ran the seven checks against the clean checkout and used Python's
`sys.settrace` to inspect `q` before normalization, `q`, `angle` and `s` at
line 1266, and the arguments entering `trigsimp` from lines 1266–1268.

| Input (scalar first) | After normalization | Angle | `s` | Three inputs to `trigsimp` |
| --- | --- | --- | --- | --- |
| `(1,0,0,0)` | `(1,0,0,0)` | 0 | 0 | `nan, nan, nan` |
| `(-1,0,0,0)` | `(1,0,0,0)` | 0 | 0 | `nan, nan, nan` |
| `(2,0,0,0)` | `(1,0,0,0)` | 0 | 0 | `nan, nan, nan` |
| `(1,0,0,1)` | `(sqrt(2)/2,0,0,sqrt(2)/2)` | π/2 | `sqrt(2)/2` | `0, 0, 1` |
| `(0,0,0,1)` | `(0,0,0,1)` | π | 1 | `0, 0, 1` |

This accounts for `identity axis`, `negative identity axis` and
`scaled identity axis`. The sign flip took effect before normalization
for −1, and normalization removed the scale for 2. All three whole
quaternions had nonzero norms. The invalid values were already present
on entry to the simplifier. Both nonzero rotations returned the z-axis.

For `identity rotation via axis and angle`, `Quaternion.rotate_point`
reconstructs a quaternion from the tuple (same file, lines 1226–1228).

```python
if isinstance(r, tuple):
    # if r is of the form (vector, angle)
    q = Quaternion.from_axis_angle(r[0], r[1])
```

I traced `from_axis_angle` (lines 650–657) with the returned pair.
The axis norm was `nan`, and multiplying the normalized components by
`sin(0)` still gave `nan`. The reconstructed quaternion was
`(1, nan, nan, nan)`, so rotating `(1, 2, 3)` gave `(nan, nan, nan)`.
Keeping the returned angle and substituting only the axis `(0, 1, 0)`
preserved the point, as did passing the original quaternion directly.
This isolates the fourth failure to the same invalid axis.

I did not investigate rounding near zero, symbolic limits or complex
components. The all-zero quaternion has zero norm and is outside these
rotation tests.

## Related issues

I found no other issue reporting this failure in the same code. I searched
SymPy and mpmath issue titles, bodies and comments for quaternion, variants
of axis-angle, `rotate_point` and `pow_cos_sin`. I also searched SymPy's
Python source for callers of `to_axis_angle` and monitored calls with
`sys.setprofile` on master.

- **#21398** questions the sign convention for negative rotations. It
  gives no zero-vector example. Tracing `Quaternion(-1, 1, 1, 1)` showed
  the sign flip with `s = sqrt(3)/2` and a valid axis.
- **#26425** reports an exception during substitution. On master,
  substituting zero into the reported rotation produced the identity
  without calling `to_axis_angle`. Only a subsequent explicit conversion
  reproduced #31799. The method appears in unrelated diff context there.
- **#21576, #28556 and #29295** concern exponential and logarithm formulas.
  I checked `quaternion.py` at `d17907e248` and `sympy-1.14.0`. Those methods
  divided by their own `vector_norm`. On master, the identity's exponential
  and logarithm and the zero quaternion's exponential all bypassed
  `to_axis_angle`.
- **#13688 and #21401** concern negative integer powers and support for
  fractional powers. The former uses `pow`, and the latter shows a
  user-defined conversion. The one internal caller, `pow_cos_sin`
  (line 1152), did reproduce the failure for the identity squared. Neither
  issue reports that path. **#19563** mentions both methods in style diagnostics.
- **#20769** discusses an undefined axis for Hamilton's operators.
  Calling `identity.axis()` also gave `nan` components, but it normalizes
  the vector part independently. **#24925** concerns a factor of two in
  `angle()`. **#24504** concerns a singular Euler decomposition and
  **#31130** concerns extracting a quaternion from a half-turn matrix.
  I ran those three examples on master and none called `to_axis_angle`.
- **#13690** concerns inversion of the zero quaternion, **#30560** a
  symbolic norm and inverse, and **#25254** norm validation during
  multiplication. In #31799 the whole quaternion normalizes successfully.
- **#15193** reports a matrix entry with the wrong sign. **#24604**
  reports an Euler singularity warning. **#17678** asks about the wording
  of `rotate_point` documentation. **#23528** lists passing axis-angle
  tests in a test log. None reports an invalid axis from conversion.

**#31800** directly references this issue but is a pull request.

I did not search external attachments or reconstruct every historical
environment. Reports that omit the search terms could have escaped the
search.
