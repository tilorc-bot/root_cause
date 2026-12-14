# 21811: refine + simplify doesn't work well for complicated formula

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21811](https://github.com/sympy/sympy/issues/21811) |
| **State** | open |
| **Labels** | `assumptions`, `simplify` |
| **Opened** | 2021-08-02 |
| **Updated** | 2021-08-02 |

## Body

I'm solving the problem is in section **Auxiliary Elements** in Polya's *How to Solve It*:

> Construct a triangle, being given one angle (*A*), the altitude (*h*) drawn from the vertex of the given angle, and the perimeter (*p*) of the triangle.

I get the solution below, and try to verify it by SymPy:

```python
from sympy import *

h, p, A = symbols("h p A", positive=True)
u = sqrt(h * p * p / 2 / (h + h * cos(A) + p * sin(A)))
v = (p - u * u * sin(A) / h) / 2
y = v + sqrt(v * v - u * u)
z = v - sqrt(v * v - u * u)
x = sqrt(y * y + z * z - 2 * y * z * cos(A))
# x, y, z are solutions

# now verify them:
xyz = x + y + z # Step A
xyz = refine(xyz, Q.positive(sin(A))) # Step B
print("x + y + z =", simplify(xyz)) # Step C
```

I used `refine` and `simplify` to expect result `x + y + z = p` but the actual output is a bit complicated:

```
x + y + z = -p*(p*sin(A)*Abs(h*cos(A) + h + p*sin(A)) - (p*sin(A) + 2*Abs(h*cos(A) + h + p*sin(A)))*(h*cos(A) + h + p*sin(A)))/(2*(h*cos(A) + h + p*sin(A))*Abs(h*cos(A) + h + p*sin(A)))
```

I have to use `simplify` -> `refine` -> `simplify` to get the expected result:

```
from sympy import *

h, p, A = symbols("h p A", positive=True)
u = sqrt(h * p * p / 2 / (h + h * cos(A) + p * sin(A)))
v = (p - u * u * sin(A) / h) / 2
y = v + sqrt(v * v - u * u)
z = v - sqrt(v * v - u * u)
x = sqrt(y * y + z * z - 2 * y * z * cos(A))
# x, y, z are solutions

# now verify them:
xyz = simplify(x + y + z) # Step A
xyz = refine(xyz, Q.positive(sin(A))) # Step B
xyz = refine(xyz, Q.positive(h + h * cos(A) + p * sin(A))) # Step B-2
print("x + y + z =", simplify(xyz)) # Step C
```

Here I added a `simplify` in *Step A*, which seems unnecessary.

And *Step B-2* is also redundant because the positive values of h, p, sin(A) guarantee `h + h * cos(A) + p * sin(A)` positive.

However, without `simplify` in *Step A* and `refine` in *Step B-2*, I cannot get the expected result.

Is that because the formula is so complicated that `simplify` doesn't work well?
