# 24439: wrong solution for reaction loads for the Beam object when using undefined variables (symbols) 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24439](https://github.com/sympy/sympy/issues/24439) |
| **State** | open |
| **Labels** | `physics.continuum_mechanics` |
| **Opened** | 2022-12-30 |
| **Updated** | 2023-01-11 |

## Body

Hello, 

The Beam.solve_for_reaction_loads() method fails to give the correct answer when the Beam has been initiated with undefined variables (i.e. symbols). 

I have defined a cantilever beam (one end fixed) with two point load (order=-1) located at the free end of the beam, and at the distance `d` from the origin.

```python
from sympy.physics.continuum_mechanics.beam import Beam
from sympy import symbols, init_printing

# init printing for ipynb
init_printing(mul_symbol='\,')

# define symbols
L, E, J, F_1, F_2, d = symbols('L E J F_1 F_2 d', positive=True)

# define the beam object with symbols
b = Beam(L, E, J)

# define the support
b.apply_support(loc=0, type='fixed')

# apply point loads
b.apply_load(F_1, start=L, order=-1)
b.apply_load(F_2, start=d, order=-1)

b.load
```
![image](https://user-images.githubusercontent.com/11796345/210058038-5a02a9aa-2b7d-43ae-ad50-501d96e2e68e.png)

The load expression looks fine, but when I solve for the reaction $M_0$, $R_0$ I get an incorrect statement:
```python
# get the reactions symbols (R_0, M_0)
reactions = [r[0] for r in b._support_as_loads]
b.solve_for_reaction_loads(*reactions)
b.reaction_loads
```
![image](https://user-images.githubusercontent.com/11796345/210058232-df7ad896-ab74-4bb1-a1f1-81f4aecde05e.png)

As you can see the reaction completely miss the $F_2$ term, which is incorrect. The correct solution should be:
$M_0 = F_1 ~  L + F_2 ~ d$
$R_0 = - (F_1+F_2)$

Since the expression is undefined, no value were given, I think that the solver assume that $d$ is greater than $L$, therefore $F_2$ result applied externally to the beam, thus it is ignored. Indeed if I apply the load $F_2$ in $L/2$ for example, the result is correct:

![image](https://user-images.githubusercontent.com/11796345/210059087-5bc7b57c-6307-44b0-b470-1ab3dc063400.png)

This means that I cannot solve symbolically a beam in a reliable way, and then substitute numeric value at the end to get numerical results. That is a bummer.

