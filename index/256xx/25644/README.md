# 25644: Taking a derivative of a function whose arguments have vectors (Matrix)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25644](https://github.com/sympy/sympy/issues/25644) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-09-07 |
| **Updated** | 2023-09-15 |

## Body

Hey, 

I am currently trying to test if I could derive a formula which I needed for my quantum chemistry programme with SymPy. 

My current problems are: 
- I am unsure how the best way to represent vectors is
  - `smp.Matrix` ?
  - `smp.Array` ? 
  - `smp.physics.vector` ? like 
```python 
N = ReferenceFrame('N')
my_vec = (x * N.x + 2 * x * N.y + 3 * x * N.z)
# or like this ? 
my_vec = (x * N.x + 2 * x * N.y + 3 * x * N.z).to_matrix(N)
```

# Goal 
My main goal is to get a final expression of a pretty long an nested derivative. 
Something like this: 
```python 
Derivative(2*pi*Sum(E^{t}_{ij}(a, b, R_x)*E^{u}_{kl}(a, b, R_y)*E^{v}_{mn}(a, b, R_z)*R_{tuv}(p, t, u, v, Matrix([
[-C_x + P_x],
[-C_y + P_y],
[-C_z + P_z]])), (t, 0, t_max), (u, 0, u_max), (v, 0, v_max))/p, A_x)
```
```math
\frac{\partial}{\partial A_{x}} \frac{2 \pi \sum_{\substack{0 \leq t \leq t_{max}\\0 \leq u \leq u_{max}\\0 \leq v \leq v_{max}}} E^{t}_{ij}{\left(a,b,R_{x} \right)} E^{u}_{kl}{\left(a,b,R_{y} \right)} E^{v}_{mn}{\left(a,b,R_{z} \right)} R_{tuv}{\left(p,t,u,v,\left[\begin{matrix}- C_{x} + P_{x}\\- C_{y} + P_{y}\\- C_{z} + P_{z}\end{matrix}\right] \right)}}{p}
```
This may look trivially 0, but $`A_x`$ can be transformed (see below), where we get a dependence on $`P_x`$ and $`R_x`$. 

Although this is actual one of three cases, actually I would like to take the derivative in terms of $`N_x`$ and then use Kronecker deltas to tell me a total formula, with $`\delta_{AN}`$, $`\delta_{BN}`$ or $`\delta_{CN}`$, but where $`A, B, C`$ can be separately variables, but also a combination of 2 could be the same. 

If I'd manage to get a formula for the first derivative, then I would like to calculate a formula for the 2nd deriv (which is my final goal).


# Problems 
## Problem 1: Substitute derivative expression (general) 
I would like (but that also did not quite work the way I wanted it to): to substitute 
$$\displaystyle \frac{\partial}{\partial A_x} = \frac ap \frac{\partial}{\partial P_x} + \frac{\partial}{\partial R_x}$$

I only managed to do this by basically including my expression that I want the derivative of in the substitution rule itself, like so: 

```python 
subst_rule1 = Eq(Derivative(main_expr_to_deriv,A_x), a/p * Derivative(main_expr_to_deriv,P_x) + Derivative(main_expr_to_deriv,R_x))
```
## Problem 2: (as title says) Derivative of a function that has a vector / Matrix as input? 
I tried varies way, but I always seem to get an error for the following code: 

```python
from sympy import symbols, Matrix, Function, Derivative

# Define the symbols and the matrix
x, y, z = symbols('x y z')
test_matr = Matrix([x, y, z])

# Define the function
test_func = Function('f')(2 * x, 3 * y, 4 * test_matr)

# Take the derivative
deriv_expr1 = Derivative(test_func, x).doit()
```


```python 
---------------------------------------------------------------------------
ShapeError                                Traceback (most recent call last)
Cell In[94], line 11
      8 test_func = Function('f')(2 * x, 3 * y, 4 * test_matr)
     10 # Take the derivative
---> 11 deriv_expr1 = Derivative(test_func, x).doit()

File /usr/lib/python3.11/site-packages/sympy/core/function.py:1607, in Derivative.doit(self, **hints)
   1605     expr = expr.doit(**hints)
   1606 hints['evaluate'] = True
-> 1607 rv = self.func(expr, *self.variable_count, **hints)
   1608 if rv!= self and rv.has(Derivative):
   1609     rv =  rv.doit(**hints)

File /usr/lib/python3.11/site-packages/sympy/core/function.py:1437, in Derivative.__new__(cls, expr, *variables, **kwargs)
   1430     if not old_v.is_scalar and not hasattr(
   1431             old_v, '_eval_derivative'):
   1432         # special hack providing evaluation for classes
   1433         # that have defined is_scalar=True but have no
   1434         # _eval_derivative defined
   1435         expr *= old_v.diff(old_v)
-> 1437 obj = cls._dispatch_eval_derivative_n_times(expr, v, count)
   1438 if obj is not None and obj.is_zero:
   1439     return obj
...
-> 2910         raise ShapeError("Matrix size mismatch.")
   2912 # honest SymPy matrices defer to their class's routine
   2913 if getattr(other, 'is_Matrix', False):

ShapeError: Matrix size mismatch.
```
