# 26611: Inconsistent Behavior of xreplace and find_dynamicsymbols in physics.mechanics module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26611](https://github.com/sympy/sympy/issues/26611) |
| **State** | open |
| **Labels** | `GSoC`, `physics.mechanics` |
| **Opened** | 2024-05-20 |
| **Updated** | 2024-06-06 |

## Body


## Context

I encountered two issues while using the `xreplace` and `find_dynamicsymbols` methods in SymPy's `physics.mechanics` module. Below is a brief code used to illustrate these issues, along with the corresponding outputs and brief explanations.

```python
import sympy as sm
import sympy.physics.mechanics as me

# Define the reference frame
N = me.ReferenceFrame('N')

# Define the dynamicsymbols
t = me.dynamicsymbols._t
u1, u2, u3, u4 = me.dynamicsymbols('u1 u2 u3 u4')
q3, q4 = me.dynamicsymbols('q3 q4')

# Define the constants
a, c, d = sm.symbols('a c d')

# Define the velocity vector N_v_Ao
vel_vec = u1 * N.x + u2 * N.y
acc_vec = vel_vec.diff(t, N)

# Create the replacement dictionary
q4_dot = q4.diff()
qd_repl = {q4_dot: u4}

# Create the replacement dictionary for u1(t) and u2(t)
ur_repl = {
    u1: (a * u3 * sm.sin(q3) * sm.sin(q4) + c * u3 * sm.cos(q3 + q4) + d * u3 * sm.cos(q3) + d * u4 * sm.cos(q3)) / sm.sin(q4),
    u2: (-a * u3 * sm.sin(q4) * sm.cos(q3) + c * u3 * sm.sin(q3 + q4) + d * u3 * sm.sin(q3) + d * u4 * sm.sin(q3)) / sm.sin(q4)
}

# Output the acceleration vector
print(acc_vec)

# Output after first replacement
print(acc_vec.xreplace(ur_repl))

# Output after second replacement
print(acc_vec.xreplace(ur_repl).xreplace(qd_repl))

# Checking for dynamic symbols
print(me.find_dynamicsymbols(acc_vec.xreplace(ur_repl), reference_frame=N))
```

## Output: 
**Note:** The numbers are referred to the four prints in the code

<img width="831" alt="Screenshot 2024-05-20 at 15 28 14" src="https://github.com/sympy/sympy/assets/118138006/c0774c64-85f0-4171-add8-532be5238e03">


## What I Want to Modify

1. **Enhance `xreplace` Method**:
   - Improve the robustness of `xreplace` to check for nested derivatives of dynamicsymbols within the expression.

2. **Improve `find_dynamicsymbols` Method**:
   - Ensure `find_dynamicsymbols` can detect and reveal the presence of nested derivatives of dynamic symbols in the provided expression.


Please @tjstienstra and @moorepants, let me know if there have been any previous discussions on this topic. I tried searching but couldn't find anything.


