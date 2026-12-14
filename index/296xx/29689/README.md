# 29689: Solving equations with vectors is inconsistent

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29689](https://github.com/sympy/sympy/issues/29689) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-04-14 |
| **Updated** | 2026-04-14 |

## Body

I tried to solve some simple equations with vectors involved. Somehow, the sympy.solve feels very inconstistent. It would be great if it works, or that there is a clear example in the documentation how to do this.

FYI: the most stable results I got by manually casting the vectors to matrixes and then solve them.

Examples
```python
import sympy as s
N = s.vector.CoordSys3D('N')

a_x, a_y, a_z = s.symbols('a_x a_y a_z')
b_x, b_y, b_z = s.symbols('b_x b_y b_z')

a = a_x*N.i + a_y*N.j + a_z*N.k
b = b_x*N.i + b_y*N.j + b_z*N.k

# Works
_eqs = a-2*b
sols = s.solve(_eqs, [a_x, a_y, a_z])

# Works
_eqs = Eq(a, 2*b)
sols = s.solve(_eqs, [a_x, a_y, a_z])

# Fails
# _eqs = Eq(a - 2*b, 0)
# sols = s.solve(_eqs, [a_x, a_y, a_z])
# TypeError: 0 cannot be interpreted correctly

# Fails
# _eqs = [a-2*b]
# sols = s.solve(_eqs, [a_x, a_y, a_z])
# TypeError: 0 cannot be interpreted correctly

# Fails
# _eqs = [Eq(a, 2*b)]
# sols = s.solve(_eqs, [a_x, a_y, a_z])
# TypeError: 0 cannot be interpreted correctly

a = a_x*N.i
b = b_x*N.i 

# Works
_eqs = a-2*b
sols = s.solve(_eqs, [a_x, a_y, a_z])

# Fails
# _eqs = a-2*b
# sols = s.solve(_eqs, [a_x])
# TypeError: 0 cannot be interpreted correctly

# Works
_eqs = (a-2*b).to_matrix(N)
sols = s.solve(_eqs, [a_x, a_y, a_z])

# Works
_eqs = Eq(a.to_matrix(N), 2*b.to_matrix(N))
sols = s.solve(_eqs, [a_x, a_y, a_z])

# Works
_eqs = Eq(a.to_matrix(N), 2*b.to_matrix(N))
sols = s.solve(_eqs, [a_x])

# Works
_eqs = Eq(a.to_matrix(N)- 2*b.to_matrix(N), s.Matrix([0,0,0]))
sols = s.solve(_eqs, [a_x])

# Fails
# _eqs = Eq(a.to_matrix(N)- 2*b.to_matrix(N), N.origin.to_matrix(N))
# sols = s.solve(_eqs, [a_x])
# AttributeError: 'Point' object has no attribute 'to_matrix'. Did you mean: 'is_Matrix'?

# Works
_eqs = Eq(a.to_matrix(N)- 2*b.to_matrix(N), (0*N.i).to_matrix(N))
sols = s.solve(_eqs, [a_x])

# Works
_eqs = [Eq(a.to_matrix(N), 2*b.to_matrix(N))]
sols = s.solve(_eqs, [a_x])
```

A bit more complicated. Try to do:
```python
c == a_vec
c == 2*b_vec
```
Expects to find 
`a_vec == 2*b_vec` or at least `a_x = 2* b_x`

But that fails:
```
c,d = s.symbols('c d')

# Fails:
_eqs = [Eq(c, a.to_matrix(N)), Eq(c, 2*b.to_matrix(N))]
# [ False, False ]

# Fails:
_eqs = [Eq(c, a), Eq(c, 2*b)]
#TypeError: c cannot be interpreted correctly
```
Sympy version `1.14.0`
