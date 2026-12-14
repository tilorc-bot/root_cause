# 29694: continuum_mechanics: max_deflection method raises errors for majority of cases and produces incorrect output when works.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29694](https://github.com/sympy/sympy/issues/29694) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-04-15 |
| **Updated** | 2026-04-21 |

## Body

I am passing E and I as 1 so that it can be visualized it with the deflection plot. It will work without passing E and I as 1 too but plot will not work with symbolic values so it cannot be visualized.

_Example: 1_
```python
E, I = 1, 1
b1 = Beam(2, E, 1.5*I)
b2 = Beam(2, E, I)
b = b1.join(b2, "fixed")
b.apply_load(-20, 0, -1)
b.apply_load(80, 0, -2)
b.apply_load(20, 4, -1)
b.bc_slope = [(0, 0)]
b.bc_deflection = [(0, 0)]
print(b.max_deflection())
b.plot_deflection()
```
Output: None

<img width="640" height="480" alt="Image" src="https://github.com/user-attachments/assets/38a165fb-34dd-45e1-8a82-f238e6bab699" />

But maximum deflection should be at (4.00000000000000, 302.222222222222)

_Example: 2_
```python
E, I = 1, 1
b = Beam(10, E, I)
r0, m0 = b.apply_support(0, type='fixed')
r4,m4 = b.apply_support(4, type='fixed')
r7,m7 = b.apply_support(7, type='fixed')
b.apply_rotation_hinge(2)
b.apply_rotation_hinge(5)
b.apply_load(-5, 0, 0, 2)
b.apply_load(-10, 6, -1)
b.apply_load(7,3,-1)
b.solve_for_reaction_loads(r0, m0, r4,m4, r7,m7)
print(b.max_deflection())
b.plot_deflection()
```
Output: TypeError: 'Interval' object is not iterable

<img width="640" height="480" alt="Image" src="https://github.com/user-attachments/assets/06cb3c4a-dcee-4935-9527-1699f44076ec" />

But maximum deflection should be at (2, 25/12)

_Example: 3_
```python
b1 = Beam(30, E, I)
b1.apply_load(-8, 0, -1)
b1.apply_load(R1, 10, -1)
b1.apply_load(R2, 30, -1)
b1.apply_load(120, 30, -2)
b1.bc_deflection = [(10, 0), (30, 0)]
b1.solve_for_reaction_loads(R1, R2)
print(b1.max_deflection())
b1.plot_deflection()
```
Output: TypeError: 'FiniteSet' object is not subscriptable

<img width="640" height="480" alt="Image" src="https://github.com/user-attachments/assets/b1866336-c60f-41c5-a759-fdf672c593ac" />

But maximum deflection should be at (0, 12000)

_Example: 4_
```python
E, I = 1, 1
b = Beam(10, E, I)
r0, m0 = b.apply_support(0, type='fixed')
r10 = b.apply_support(loc=10, type='pin')
b.apply_rotation_hinge(5)
b.apply_load(5, 5, -1)
b.solve_for_reaction_loads(r0, m0, r10)
print(b.max_deflection())
b.plot_deflection()
```
Output: None

<img width="640" height="480" alt="Image" src="https://github.com/user-attachments/assets/9d96b165-fdc4-4f61-a6f2-b0caa726f0a2" />

But maximum deflection should be at (5, 625/3).


