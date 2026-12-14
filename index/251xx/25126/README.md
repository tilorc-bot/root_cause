# 25126: wrong solution when constant distributed load over a hinged applied

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25126](https://github.com/sympy/sympy/issues/25126) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-05-10 |
| **Updated** | 2023-05-10 |

## Body

Hello,

I figured completely different results in a beam system if one applied a constant distributed load over a position where a hinge is located. Assume the hinge is located at position l and the constant load reaches from zero to 3/2*l, then the first version which is appended gives wrong results but if you split the load over the hinge like in version 2 it is correct.  

Version 1:
E,I = symbols('E I')
l,q0 = symbols('l q0',positive=True)
A,B,C = symbols('A B C')

# beam
b1 = Beam(l,E,I)
b2 = Beam(3/2*l,E,I)
b=b1.join(b2,"hinge")

# loads
b.apply_load(q0,0,0,end=3/2*l)

# reaction forces
b.apply_load(A,0,-1)
b.apply_load(B,3/2*l,-1)
b.apply_load(C,5/2*l,-1)

# boundary conditions
b.bc_deflection=[(0,0),(3/2*l,0),(5/2*l,0)]

# solve
b.solve_for_reaction_loads(A,B,C)
print(b.reaction_loads)

Version 2:
E,I = symbols('E I')
l,q0 = symbols('l q0',positive=True)
A,B,C = symbols('A B C')

# beam
b1 = Beam(l,E,I)
b2 = Beam(3/2*l,E,I)
b=b1.join(b2,"hinge")

# loads
b.apply_load(q0,0,0,end=l)
b.apply_load(q0,1.00000001*l,0,end=3/2*l)

# reaction forces
b.apply_load(A,0,-1)
b.apply_load(B,3/2*l,-1)
b.apply_load(C,5/2*l,-1)

# boundary conditions
b.bc_deflection=[(0,0),(3/2*l,0),(5/2*l,0)]

# solve
b.solve_for_reaction_loads(A,B,C)
print(b.reaction_loads)
