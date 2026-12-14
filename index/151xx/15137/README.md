# 15137: when sin**2 + cos**2 can be simplified to 1?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15137](https://github.com/sympy/sympy/issues/15137) |
| **State** | open |
| **Labels** | `matrices`, `simplify` |
| **Opened** | 2018-08-24 |
| **Updated** | 2019-01-31 |

## Body

it seems that the simple math expression can be simplyfied
```python
u = sympy.symbols('u', real=True)

t = sympy.sin(u)**2 + sympy.cos(u)**2
print('sympy.sin(u)**2 + sympy.cos(u)**2')
print('    is ',  t)
print('    can be simplified to', t.simplify())
print()

t = sympy.sin(u/100)**2 + sympy.cos(u/100)**2
print('sympy.sin(u/100)**2 + sympy.cos(u/100)**2')
print('    is ',  t)
print('    can be simplified to', t.simplify())
print()

print(sympy.sqrt(sympy.sin(u/100)**2 + sympy.cos(u/100)**2).simplify())
print(((sympy.sin(u/100)**2 + sympy.cos(u/100)**2)**0.5).simplify())

print(sympy.sqrt(sympy.sin(u/100)*sympy.sin(u/100) + sympy.cos(u/100)*sympy.cos(u/100)).simplify())
print(((sympy.sin(u/100)*sympy.sin(u/100) + sympy.cos(u/100)*sympy.cos(u/100))**0.5).simplify())
print()
```
says
```
sympy.sin(u)**2 + sympy.cos(u)**2
    is  sin(u)**2 + cos(u)**2
    can be simplified to 1

sympy.sin(u/100)**2 + sympy.cos(u/100)**2
    is  sin(u/100)**2 + cos(u/100)**2
    can be simplified to 1

1
1
1
1
```

then the more complex one fails
```python
t = sympy.Matrix([-100*sympy.sin(u/100)+100, 100*sympy.cos(u/100), u-u])
t_d1 = t.diff(u, 1)
print('dt/du is ', t_d1)
print('    the norm is ', t_d1.norm())
print('    the norm can be simplified to ', t_d1.norm().simplify())
t_n = t_d1.normalized()
print('    the normalized vertcor is ', t_n)
t_n.simplify()
print('    the normalized vertcor can be simplified to ', t_n)
print()
```
says
```
dt/du is  Matrix([[-cos(u/100)], [-sin(u/100)], [0]])
    the norm is  sqrt(sin(u/100)**2 + cos(u/100)**2)
    the norm can be simplified to  1
    the normalized vertcor is  Matrix([[-cos(u/100)/sqrt(sin(u/100)**2 + cos(u/100)**2)], [-sin(u/100)/sqrt(sin(u/100)**2 + cos(u/100)**2)], [0]])
    the normalized vertcor can be simplified to  Matrix([[-cos(u/100)/sqrt(sin(u/100)**2 + cos(u/100)**2)], [-sin(u/100)/sqrt(sin(u/100)**2 + cos(u/100)**2)], [0]])
```
as we can see, the normalized vertcor in the last line is not `[-cos(u/100), -sin(u/100), 0]`. I don't know whether this has the common reason as that in https://github.com/sympy/sympy/issues/15129
