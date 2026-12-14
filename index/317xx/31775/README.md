# 31775: Multiplying multiple ThinLens onto BeamParameter hangs/times out

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31775](https://github.com/sympy/sympy/issues/31775) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-12-14 |
| **Updated** | 2026-12-14 |

## Body

Multiplying a few numeric ThinLens matrices onto BeamParameter(530e-9, 1, w=0.001) (the docstring example) hangs.
- after 2 lenses: z is already 11553 characters long, its value is just -0.402705
- 3rd lens: does not finish (gave up after 60 s)
- workaround: multiplying the lenses one at a time causes the hang, for some reason if I multiply them together first, then multiply onto the BeamParameter, it's fine
- expected: a numeric beam through numeric lenses stays a small expression / returns quickly
- versions: SymPy 1.14.0 and 1.15.0rc3

```python
import time
from sympy.physics.optics import BeamParameter, ThinLens

p = BeamParameter(530e-9, 1, w=0.001)
p1 = ThinLens(0.5) * p
p2 = ThinLens(2) * p1
print(len(str(p2.z)), float(p2.z))   # 11553 -0.402705...
p3 = ThinLens(3) * p2                # does not finish

# same lenses multiplied together first: instant, small, still symbolic in pi
r = (ThinLens(3) * ThinLens(2) * ThinLens(0.5)) * p
print(r.z, float(r.z))               # (-10.0866...*pi**2 - 1.8333...)/(3.3611... + 28.5787...*pi**2) -0.355208...

# workaround: numeric z_r
q = BeamParameter(530e-9, 1, z_r=float(p.z_r.evalf()))
t0 = time.monotonic()
r = ThinLens(3) * (ThinLens(2) * (ThinLens(0.5) * q))
print(time.monotonic() - t0, r.z)    # ~0.03 s, -0.355208...
```

Relevant code: https://github.com/sympy/sympy/blob/sympy-1.14.0/sympy/physics/optics/gaussopt.py#L134-L139

Disclosure: the bug was found using testing techniques that involve LLMs

