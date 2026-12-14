# 25869: Wrong result in simple PDE

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25869](https://github.com/sympy/sympy/issues/25869) |
| **State** | open |
| **Labels** | `solvers.pdsolve` |
| **Opened** | 2023-11-04 |
| **Updated** | 2024-02-11 |

## Body

Hi, 
I believe the following a simple bug: it's just that Sympy replaced one variable by another.

In the example below, Sympy answers 
$U{\left(\eta,\xi \right)} = \left(- a b + 2 \cosh{\left(a \textcolor{red}{\xi} \right)} + 2\right) F{\left(\xi \right)}$
but the correct answer is 
$U{\left(\eta,\xi \right)} = \left(- a b + 2 \cosh{\left(a \textcolor{red}{\eta} \right)} + 2\right) F{\left(\xi \right)}$

## Minimum working example:
Context: We're trying to solve a Linear first order homogeneous PDE with non constant coefficients but which only features a partial derivative in one variable ($\eta$) and where all coefficients only depend on that one variable. The other variable, $\xi$, doesn't appear at all. One would expect the solution to be in terms of $\eta$ with only the arbitrary function of integration in terms of $\xi$. Sympy gets confused and gives the answer all in terms of $\xi$.

```python
import sympy as sp
# Constants
a = sp.Symbol('a', real=True)
b = sp.Symbol('b', real=True)

# Variables
xi = sp.Symbol("xi")
eta = sp.Symbol("eta")

# Our function to solve for and its partial derivative with respect to Eta
U_fun = sp.Function('U')(eta,xi)
U_fun_diff_eta = U_fun.diff(eta)

coeff_U = a**2*b*(1 - sp.exp(a*eta))*(sp.exp(a*eta) + 1)*sp.exp(a*eta)/(a*b*sp.exp(a*eta) - (sp.exp(a*eta) + 1)**2) # Only depends on Eta
coeff_delU_delEta = -(a*b*sp.exp(a*eta)) # Only depends on Eta
display(coeff_U, coeff_delU_delEta)
```
Output:
$\displaystyle \frac{a^{2} b \left(1 - e^{a \eta}\right) \left(e^{a \eta} + 1\right) e^{a \eta}}{a b e^{a \eta} - \left(e^{a \eta} + 1\right)^{2}}$
$\displaystyle - a b e^{a \eta}$

```python
# That would be a ODE had I not defined U as a function of 2 variables.
PDE = sp.Eq(coeff_delU_delEta * U_fun_diff_eta + coeff_U * U_fun, 0)
PDE
```
Output:
$\displaystyle \frac{a^{2} b \left(1 - e^{a \eta}\right) \left(e^{a \eta} + 1\right) U{\left(\eta,\xi \right)} e^{a \eta}}{a b e^{a \eta} - \left(e^{a \eta} + 1\right)^{2}} - a b e^{a \eta} \frac{\partial}{\partial \eta} U{\left(\eta,\xi \right)} = 0$

```python
sp.pdsolve(PDE, U_fun)
```
Output:
$\displaystyle U{\left(\eta,\xi \right)} = \left(- a b + 2 \cosh{\left(a \xi \right)} + 2\right) F{\left(\xi \right)}$


## Other considerations
I can get the right answer if I convert it into an ODE, solve it as an ODE, and them change the arbitrary constant into an arbitrary function of the non present variable

```python
U_fun_only_eta = sp.Function('U')(eta)
U_fun_eta_diff_eta = U_fun_only_eta.diff(eta)
ODE_eta = PDE.subs({U_fun_diff_eta: U_fun_eta_diff_eta,
                    U_fun: U_fun_only_eta})
ODE_eta
```
Output:
$\displaystyle \frac{a^{2} b \left(1 - e^{a \eta}\right) \left(e^{a \eta} + 1\right) U{\left(\eta \right)} e^{a \eta}}{a b e^{a \eta} - \left(e^{a \eta} + 1\right)^{2}} - a b e^{a \eta} \frac{d}{d \eta} U{\left(\eta \right)} = 0$

```python
sol_ode = sp.dsolve(ODE_eta, U_fun_only_eta)
sol_ode
```
Output:
$\displaystyle U{\left(\eta \right)} = C_{1} \left(- a b + 2 \cosh{\left(a \eta \right)} + 2\right)$

```python
sol_ode.subs( {sp.Symbol("C1"): sp.Function("F")(xi)})
```
Output:
$\displaystyle U{\left(\eta \right)} = \left(- a b + 2 \cosh{\left(a \eta \right)} + 2\right) F{\left(\xi \right)}$



