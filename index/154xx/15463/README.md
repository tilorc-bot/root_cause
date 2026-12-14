# 15463: linsolve & solve_linear_system fail for symbolic RHS

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15463](https://github.com/sympy/sympy/issues/15463) |
| **State** | open |
| **Labels** | `matrices`, `solvers`, `solvers.solve`, `solvers.solveset` |
| **Opened** | 2018-11-07 |
| **Updated** | 2021-02-13 |

## Body

Possibly related: #14594

Here is hopefully a helpful analysis of a simple system: mass flow in / out / between N = 2 compartments, where we solve for the flows between compartments `z` to ensure no change in mass `x`.

We can see that both `linsolve` and `solve_linear_system` fail only when the system RHS `b` is symbolic, but not when it is a value - e.g. `[+0.1,-0.1]`. Whether the matrix entries (derived from `x`) are symbolic or not appears not to matter.

```python
import sympy as sy
N = 2
z = [sy.Symbol('z'+str(i+1)+str(j+1)) for i in range(N) for j in range(N) if not i==j]

def run(x,b,solver):
  iz = [(i,j) for i in range(N) for j in range(N) if i is not j]
  iv = [i*N+j for i in range(N) for j in range(N) if i is not j]
  A = [ [-x[zi[0]] if zi[0] == i else 
          x[zi[0]] if zi[1] == i else 0
          for zi in iz
        ] for i in range(N)
      ]
  Az  = sy.Matrix([[ai*zi for ai,zi in zip(row,z)] for row in A])
  bAz = sy.Matrix([list(Az[ri,:])+[bi] for ri,bi in zip(range(N),b)])
  print('-'*40)
  print('SYSTEM:')
  print('\n'.join(['  0 = '+' + '.join([str(bAz[i,j]) for j in range(N*(N-1)+1)])  for i in range(N)]))
  print('SOLUTION:')
  print('  '+str(solver(bAz,*z)))

for b in [[+0.1,-0.1], [sy.Symbol('b'+str(i+1)) for i in range(N)]]:
  for x in [[0.2,0.8], sy.Matrix([sy.Symbol('x'+str(i+1)) for i in range(N)])]:
    for solver in [sy.solve_linear_system,sy.linsolve]:
      run(x,b,solver)
```
<details>
  <summary>Results: [click to expand]</summary><p>
<pre>
-----------------------------------------
SYSTEM:
  0 = -0.2*z12 + 0.8*z21 + 0.100000000000000
  0 = 0.2*z12 + -0.8*z21 + -0.100000000000000
SOLUTION:
  {z12: (4.0*z21**2 - 0.5)/z12}
----------------------------------------
SYSTEM:
  0 = -0.2*z12 + 0.8*z21 + 0.100000000000000
  0 = 0.2*z12 + -0.8*z21 + -0.100000000000000
SOLUTION:
  {((4.0*z21**2 - 0.5)/z12, z21)}
----------------------------------------
SYSTEM:
  0 = -x1*z12 + x2*z21 + 0.100000000000000
  0 = x1*z12 + -x2*z21 + -0.100000000000000
SOLUTION:
  {z12: (x2*z21**2 - 0.1)/(x1*z12)}
----------------------------------------
SYSTEM:
  0 = -x1*z12 + x2*z21 + 0.100000000000000
  0 = x1*z12 + -x2*z21 + -0.100000000000000
SOLUTION:
  {((x2*z21**2 - 0.1)/(x1*z12), z21)}
----------------------------------------
SYSTEM:
  0 = -0.2*z12 + 0.8*z21 + b1
  0 = 0.2*z12 + -0.8*z21 + b2
SOLUTION:
  None
----------------------------------------
SYSTEM:
  0 = -0.2*z12 + 0.8*z21 + b1
  0 = 0.2*z12 + -0.8*z21 + b2
SOLUTION:
  EmptySet()
----------------------------------------
SYSTEM:
  0 = -x1*z12 + x2*z21 + b1
  0 = x1*z12 + -x2*z21 + b2
SOLUTION:
  None
----------------------------------------
SYSTEM:
  0 = -x1*z12 + x2*z21 + b1
  0 = x1*z12 + -x2*z21 + b2
SOLUTION:
  EmptySet()
</pre>
</p></details>

