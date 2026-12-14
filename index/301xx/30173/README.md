# 30173: InconsistentAssumptions Error During Integration and/or Simplification of Expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30173](https://github.com/sympy/sympy/issues/30173) |
| **State** | open |
| **Labels** | `assumptions`, `multithreading` |
| **Opened** | 2026-07-30 |
| **Updated** | 2026-07-31 |

## Body

I am having a rather puzzling error that first occurred when I attempted integration of a very-complex symbolic expression, but then also occurred later when I attempted to split the integration expression then pre-simplify each sub-term and integrate on it's own thread (importantly this second case the same error occurred during the simplification step, prior to the integration).

Error (this is from the second case I mentioned above, but I believe the errors were near identical if not exactly the same):
```powershell
Exception in thread Thread-7 (integrate_term):
Traceback (most recent call last):
  File "C:\<User>\Model Calculation\.venv\Lib\site-packages\sympy\core\assumptions.py", line 499, in getit
    return self._assumptions[fact]
           ~~~~~~~~~~~~~~~~~^^^^^^
KeyError: 'negative'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "C:\<User>\AppData\Roaming\uv\python\cpython-3.14.2+freethreaded-windows-x86_64-none\Lib\threading.py", line 1082, in _bootstrap_inner
    self._context.run(self.run)
    ~~~~~~~~~~~~~~~~~^^^^^^^^^^
  File "C:\<User>\AppData\Roaming\uv\python\cpython-3.14.2+freethreaded-windows-x86_64-none\Lib\threading.py", line 1024, in run
    self._target(*self._args, **self._kwargs)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\<User>\Model Calculation\allan_deviation.py", line 168, in integrate_term
    simplified_term = simplify(term)
  File "C:\<User>\Model Calculation\.venv\Lib\site-packages\sympy\simplify\simplify.py", line 713, in simplify
    expr = trigsimp(expr, deep=True)
  File "C:\<User>\Model Calculation\.venv\Lib\site-packages\sympy\simplify\trigsimp.py", line 564, in trigsimp
    expr_simplified = trigsimpfunc(expr)
  File "C:\<User>\Model Calculation\.venv\Lib\site-packages\sympy\simplify\trigsimp.py", line 557, in <lambda>
    'matching': (lambda x: futrig(x)),
                           ~~~~~~^^^
  File "C:\<User>\Model Calculation\.venv\Lib\site-packages\sympy\simplify\trigsimp.py", line 1158, in futrig
    e = bottom_up(e, _futrig)
  File "C:\<User>\Model Calculation\.venv\Lib\site-packages\sympy\core\traversal.py", line 237, in bottom_up
    rv = F(rv)
  File "C:\<User>\Model Calculation\.venv\Lib\site-packages\sympy\simplify\trigsimp.py", line 1225, in _futrig
    e = greedy(tree, objective=Lops)(e)
  File "C:\<User>\Model Calculation\.venv\Lib\site-packages\sympy\strategies\core.py", line 150, in minrule
    return min([rule(expr) for rule in rules], key=objective)
                ~~~~^^^^^^
  File "C:\<User>\Model Calculation\.venv\Lib\site-packages\sympy\strategies\core.py", line 64, in chain_rl
    expr = rule(expr)
  File "C:\<User>\Model Calculation\.venv\Lib\site-packages\sympy\simplify\fu.py", line 764, in TR10i
    return bottom_up(rv, f)
  File "C:\<User>\Model Calculation\.venv\Lib\site-packages\sympy\core\traversal.py", line 234, in bottom_up
    args = tuple([bottom_up(a, F, atoms, nonbasic) for a in args])
                  ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\<User>\Model Calculation\.venv\Lib\site-packages\sympy\core\traversal.py", line 234, in bottom_up
    args = tuple([bottom_up(a, F, atoms, nonbasic) for a in args])
                  ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\<User>\Model Calculation\.venv\Lib\site-packages\sympy\core\traversal.py", line 237, in bottom_up
    rv = F(rv)
  File "C:\<User>\Model Calculation\.venv\Lib\site-packages\sympy\simplify\fu.py", line 759, in f
    rv = do(rv)  # final pass to resolve any new inducible pairs
  File "C:\<User>\Model Calculation\.venv\Lib\site-packages\sympy\simplify\fu.py", line 686, in do
    new = do(was)
  File "C:\<User>\Model Calculation\.venv\Lib\site-packages\sympy\simplify\fu.py", line 700, in do
    split = trig_split(*args, two=True)
  File "C:\<User>\Model Calculation\.venv\Lib\site-packages\sympy\simplify\fu.py", line 1785, in trig_split
    gcd = a.gcd(b).as_expr()
          ~~~~~^^^
  File "C:\<User>\Model Calculation\.venv\Lib\site-packages\sympy\core\exprtools.py", line 747, in gcd
    lt = (exp - other.factors[factor]).is_negative
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\<User>\Model Calculation\.venv\Lib\site-packages\sympy\core\assumptions.py", line 503, in getit
    return _ask(fact, self)
  File "C:\<User>\Model Calculation\.venv\Lib\site-packages\sympy\core\assumptions.py", line 610, in _ask
    assumptions._tell(fact, None)
    ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^
  File "C:\<User>\Model Calculation\.venv\Lib\site-packages\sympy\core\facts.py", line 591, in _tell
    raise InconsistentAssumptions(self, k, v)
sympy.core.facts.InconsistentAssumptions: {
        algebraic: True,
        commutative: True,
        complex: True,
        composite: False,
        extended_negative: True,
        extended_nonnegative: False,
        extended_nonpositive: True,
        extended_nonzero: True,
        extended_positive: False,
        extended_real: True,
        finite: True,
        hermitian: True,
        imaginary: False,
        infinite: False,
        integer: True,
        irrational: False,
        negative: True,
        noninteger: False,
        nonnegative: False,
        nonpositive: True,
        nonzero: True,
        positive: False,
        prime: False,
        rational: True,
        real: True,
        transcendental: False,
        zero: False}, negative=None
```

---

## Scripts

Here is the complete source code I have been running (I have trimmed out old unused sections to focus on the important parts but may have made small syntax mistakes doing so, shouldn't effect the presence of this error):

First this script ([model_open_polar.py](https://github.com/user-attachments/files/30549495/model_open_polar.py)) to calculate the model and save the pickled result to be used in following scripts (since these get fairly long-running):
```python
# Script to calculate the open-loop slow-time polar-form equations for a harmonically forced parametrically pumped nonlinear oscillator
# Uses method of averaging peturbation strategy to derive the equations symbolically with sympy

import pickle

from sympy import symbols
from sympy.core.add import Add
from sympy.core.function import diff, expand, Function
from sympy.core.numbers import pi
from sympy.core.relational import Eq
from sympy.functions import cos, sin
from sympy.integrals import integrate
from sympy.printing.pretty import pretty
from sympy.simplify import denom, simplify, trigsimp
from sympy.solvers import solve


# Functions and symbols
# r and phi_x are defined as functions of time t
# for the initial symbolic derivations
r, phi_x = symbols("r ɸ_x", cls=Function, real=True)
# But, integration will need to treat r(t), ṙ(t), ɸ_x(t), & ɸ̇_x(t) as constants so define replacement symbols here
r_, r_dot_, phi_x_, phi_x_dot_ = symbols("r ṙ ɸ_x ɸ̇_x", real=True)
# Real *and* positive parameters (specify to help Sympy solvers)
omega, t, omega_0, Q, lambda_, f_0 = symbols("ω t ω_0 Q λ f_0", real=True, positive=True)
# Real parameters
eta, alpha, beta, zeta, psi, phi_h = symbols("η α β ζ ψ ɸ_h", real=True)


# x(t) | Assumed solution form
x = r(t) * cos(omega * t + phi_x(t))

# Constraint equation governing ṙ(t) and ɸ̇(t)
constraint = r(t).diff(t) * cos(omega * t + phi_x(t)) - r(t) * phi_x(t).diff(t) * sin(omega * t + phi_x(t))

# ẋ(t) | Must substitute constraint equation, otherwise there are too many degrees of freedom
x_dot = simplify(expand(x.diff(t)).subs(constraint, 0))

# ẍ(t) | No need to subsitute constraint equation again, it only applies to ẋ(t)
x_ddot = x_dot.diff(t)



# EOM | Equation of motion (move all terms to LHS since Sympy treats expressions as equations equal to zero)
#   -> #1 is the old model that matches Bousse's IEEE Conference paper with the phase shift in the drive term
#   -> #2 is a recalculated model with the phase shift in the parametric pumping term which makes more sense to me and aligns wiht the measurement process
#   -> #3 is same as #2 except it adds a dedicated phase term (phi_h) to the harmonic forcing
#   -> #4 is same as #3 but without nonlinear damping and seventh order stiffening
# EOM = x_ddot + ( (omega_0 / Q) * x_dot ) + ( eta * x**2 * x_dot ) + ( omega_0**2 * x ) + ( alpha * x**3 ) + ( beta_ * x**5 ) + ( zeta_ * x**7 ) + ( lambda_ * cos(2 * omega * t) * x ) - ( f_0 * cos(omega * t + psi) )
# EOM = x_ddot + ( (omega_0 / Q) * x_dot ) + ( eta * x**2 * x_dot ) + ( omega_0**2 * x ) + ( alpha * x**3 ) + ( beta * x**5 ) + ( zeta * x**7 ) + ( lambda_ * cos(2 * omega * t + psi) * x ) - ( f_0 * cos(omega * t) )
# EOM = x_ddot + ( (omega_0 / Q) * x_dot ) + ( eta * x**2 * x_dot ) + ( omega_0**2 * x ) + ( alpha * x**3 ) + ( beta * x**5 ) + ( zeta * x**7 ) + ( lambda_ * cos(2 * omega * t + psi) * x ) - ( f_0 * cos(omega * t + phi_h) )
EOM = x_ddot + ( (omega_0 / Q) * x_dot ) + ( omega_0**2 * x ) + ( alpha * x**3 ) + ( beta * x**5 ) + ( lambda_ * cos(2 * omega * t + psi) * x ) - ( f_0 * cos(omega * t + phi_h) )


# Period for averaging
tau = 2 * pi / omega

#
# Solve for ṙ
#

# Solve for equation governing ṙ(t) from the constraint equation:
phi_x_dot = solve(Eq(constraint, 0), phi_x(t).diff(t), rational=False, simplify=False)[0]

# Substitute ɸ̇_x(t) back into ẍ(t) to eliminate ɸ̇_x(t)
x_ddot_r = expand(x_ddot).subs(phi_x(t).diff(t), phi_x_dot)

# Substitute ẍ(t) back into EOM to get r-specific EOM
EOM_r = EOM.subs(x_ddot, x_ddot_r)

# Multiply through by denominator of ɸ̇(t) to eliminate fractions
EOM_r = expand(EOM_r) * denom(phi_x_dot)

# Substitute ṙ(t), r(t), and ɸ(t) with ṙ, r, and ɸ respectively
# Must substitute for ṙ(t) first to avoid conflict with r(t)
EOM_r = expand(EOM_r).subs(r(t).diff(t), r_dot_).subs(r(t), r_).subs(phi_x(t), phi_x_)

# Average terms in r-specific EOM over one period
EOM_r_int_terms = []
for term in Add.make_args(expand(EOM_r)):
    EOM_r_int_terms.append(
        simplify(trigsimp(expand(
            integrate(term, (t, 0, tau))
        )))
    )
EOM_r_int = expand(Add(*EOM_r_int_terms))


# Solve for ṙ
r_dot_eq = expand(solve(EOM_r_int, r_dot_)[0])


# Display result
print(f"\n\n{pretty(r_dot_, use_unicode=True)} = 0 =\n{pretty(r_dot_eq, use_unicode=True)}\n")

#
#
#

#
# Solve for ɸ̇_x
#

# Solve for equation governing ɸ̇(t) from the constraint equation:
r_dot = solve(Eq(constraint, 0), r(t).diff(t), rational=False, simplify=False)[0]

# Substitute ṙ(t) back into ẍ(t) to eliminate ṙ(t)
x_ddot_phi = expand(x_ddot).subs(r(t).diff(t), r_dot)

# Substitute ẍ(t) back into EOM to get ɸ_x-specific EOM
EOM_phi_x = EOM.subs(x_ddot, x_ddot_phi)

# Multiply through by denominator of ṙ(t) to eliminate fractions
EOM_phi_x = expand(EOM_phi_x) * denom(r_dot)

# Substitute ɸ̇_x(t), ɸ_x(t), and r(t) with ɸ̇_x, ɸ_x, and r respectively
# Must substitute for ɸ̇_x(t) first to avoid conflict with ɸ_x(t)
EOM_phi_x = expand(EOM_phi_x).subs(phi_x(t).diff(t), phi_x_dot_).subs(phi_x(t), phi_x_).subs(r(t), r_)

# Average terms in ɸ_x-specific EOM over one period
EOM_phi_x_int_terms = []
for term in Add.make_args(expand(EOM_phi_x)):
    EOM_phi_x_int_terms.append(
        simplify(trigsimp(expand(
            integrate(term, (t, 0, tau))
        )))
    )
EOM_phi_x_int = expand(Add(*EOM_phi_x_int_terms))

# Solve for ɸ̇
phi_x_dot_eq = expand(solve(EOM_phi_x_int, phi_x_dot_)[0])


# Display result
print(f"\n\n{pretty(phi_x_dot_, use_unicode=True)} = 0 =\n{pretty(phi_x_dot_eq, use_unicode=True)}\n")

#
#
#

# Save model equations
with open(f"{__file__.replace('.py', '.pickle')}", "wb") as f:
    pickle.dump(
        {
            "system": {
                r_dot_: r_dot_eq,
                phi_x_dot_: phi_x_dot_eq
            },
            "symbols": {
                "r": r,
                "r_": r_,
                "r_dot": r_dot,
                "r_dot_": r_dot_,
                "phi_x": phi_x,
                "phi_x_": phi_x_,
                "phi_x_dot": phi_x_dot,
                "phi_x_dot_": phi_x_dot_,
                "omega": omega,
                "t": t,
                "omega_0": omega_0,
                "Q": Q,
                "lambda_": lambda_,
                "f_0": f_0,
                "eta": eta,
                "alpha": alpha,
                "beta": beta,
                "zeta": zeta,
                "psi": psi,
                "phi_h": phi_h
            }
        },
        f
    )
```
This returns the following:
```powershell
ṙ = 0 =
f₀⋅sin(ɸₕ - ɸₓ)     r⋅λ⋅sin(2⋅ɸₓ - ψ)    r⋅ω₀
─────────────── + ───────────────── - ────
      2⋅ω                 4⋅ω           2⋅Q


ɸ̇ₓ = 0 =
                       4        2                             2
  f₀⋅cos(ɸₕ - ɸₓ)    5⋅r ⋅β    3⋅r ⋅α    λ⋅cos(2⋅ɸₓ - ψ)    ω    ω₀
- ─────────────── + ────── + ────── + ─────────────── - ─ + ───
       2⋅r⋅ω          16⋅ω      8⋅ω            4⋅ω         2   2⋅ω
```

I then use the previous result ([model_open_polar.pickle](https://github.com/user-attachments/files/30549626/model_open_polar.zip)) in this next script ([state_space_model.py](https://github.com/user-attachments/files/30549497/state_space_model.py)):
```python
# Script to calculate the state-space representation of the closed-loop system using the method-of-averaging-solved
# polar form equations. The state variables are the perturbations of the slow-time polar form variables r and phi_x,
# and the state inputs are the perturbations of the driving amplitude f_0 and driving phase phi_h.

import pickle
from threading import Thread

from sympy import symbols
from sympy.core.function import diff, expand
from sympy.core.relational import Eq
from sympy.matrices import Matrix, MatrixSymbol
from sympy.printing.pretty import pretty
from sympy.simplify import simplify, trigsimp
from sympy.solvers import solve


# Load system and symbols
with open("model_open_polar.pickle", "rb") as f:
    saved = pickle.load(f)

# Extract symbols and equations 
r_ = saved["symbols"]["r_"]
r_dot_ = saved["symbols"]["r_dot_"]
phi_x_ = saved["symbols"]["phi_x_"]
phi_x_dot_ = saved["symbols"]["phi_x_dot_"]
f_0 = saved["symbols"]["f_0"]
lambda_ = saved["symbols"]["lambda_"]
phi_h = saved["symbols"]["phi_h"]

r_dot_eq = saved["system"][r_dot_]
phi_x_dot_eq = saved["system"][phi_x_dot_]


# Solve for f_0 at equilibrium (r_dot_eq = 0) to simplify the matrix elements
f_0_sub = simplify(trigsimp(expand(solve(Eq(r_dot_eq, 0), f_0)[0])))
print(f"\n\nf_0 at equilibrium: \n{pretty(f_0_sub, use_unicode=True)}\n")

# Calculate state space equation matricies by differentiating the r_dot_eq and phi_x_dot_eq with respect to the
# variables r and phi_x, and differentiating the r_dot_eq and phi_x_dot_eq with respect to the variables f_0 and phi_h.
# Note: The state and input variables do not get replaced with variables for their initial conditions here, but that
# step should be implied throughout the rest of the calculations.
# Equation Form: x_dot = Dx + Eu    # Manzaneque et al., Phys. Rev. Applied (2023)
D_11 = simplify(trigsimp(expand(diff(r_dot_eq, r_).subs({f_0: f_0_sub}))))
D_12 = simplify(trigsimp(expand(diff(r_dot_eq, phi_x_).subs({f_0: f_0_sub}))))
D_21 = simplify(trigsimp(expand(diff(phi_x_dot_eq, r_).subs({f_0: f_0_sub}))))
D_22 = simplify(trigsimp(expand(diff(phi_x_dot_eq, phi_x_).subs({f_0: f_0_sub}))))

E_11 = simplify(trigsimp(expand(diff(r_dot_eq, f_0).subs({f_0: f_0_sub}))))
E_12 = simplify(trigsimp(expand(diff(r_dot_eq, phi_h).subs({f_0: f_0_sub}))))
E_21 = simplify(trigsimp(expand(diff(phi_x_dot_eq, f_0).subs({f_0: f_0_sub}))))
E_22 = simplify(trigsimp(expand(diff(phi_x_dot_eq, phi_h).subs({f_0: f_0_sub}))))

D = Matrix([[D_11, D_12], [D_21, D_22]])
E = Matrix([[E_11, E_12], [E_21, E_22]])

print(f"\n\nD = \n{pretty(D, use_unicode=True)}\n")
print(f"\n\nE = \n{pretty(E, use_unicode=True)}\n")


# Calculate the system in the Laplace domain
# X(s) = H(s) * U(s)
# where H(s) = (sI - D)^-1 * E
s = symbols("s", imaginary=True)

H: Matrix = ((s * Matrix.eye(2)) - D).inv() * E
print("\n\nH(s) solved. Simplifying...")

H_list: list[list] = Matrix.zeros(2, 2).tolist()
H_threads: list[Thread] = []
def simplify_H(term, row_index, column_index):
    simplified_term = simplify(trigsimp(expand(term)))
    H_list[row_index][column_index] = simplified_term
for i, row in enumerate(H.tolist()):
    for j, term in enumerate(row):
        thread = Thread(target=simplify_H, args=(term, i, j,))
        thread.start()
        H_threads.append(thread)
for thread in H_threads:
    thread.join()
H = Matrix(H_list)


print(f"\n\nH = \n{pretty(H, use_unicode=True)}\n")



# PLL feedback matrix (Unknown derivation)
B = Matrix([[0, 0], [0, 1]])

print(f"\n\nB = \n{pretty(B, use_unicode=True)}\n")



# Calculate the closed-loop transfer function matrix
# J(s) = (I - H(s) * B)^-1 * H(s)
J = (Matrix.eye(2) - H * B).inv() * H
print("\n\nJ(s) solved. Simplifying...")

J_list: list[list] = Matrix.zeros(2, 2).tolist()
J_threads: list[Thread] = []
def simplify_J(term, row_index, column_index):
    simplified_term = simplify(trigsimp(expand(term)))
    J_list[row_index][column_index] = simplified_term
for i, row in enumerate(H.tolist()):
    for j, term in enumerate(row):
        thread = Thread(target=simplify_J, args=(term, i, j,))
        thread.start()
        J_threads.append(thread)
for thread in J_threads:
    thread.join()
J = Matrix(J_list)


# Save results
symbols_ = saved["symbols"].copy()
D_, E_, H_, B_, J_ = MatrixSymbol("D", 2, 2), MatrixSymbol("E", 2, 2), MatrixSymbol("H", 2, 2), MatrixSymbol("B", 2, 2), MatrixSymbol("J", 2, 2)
symbols_.update({
    "s": s,
    "D": D_,
    "E": E_,
    "H": H_,
    "B": B_,
    "J": J_
})
with open(f"{__file__.replace('.py', '.pickle')}", "wb") as f:
    pickle.dump(
        {
            "model": {
                f_0: f_0_sub,
                D_: D,
                E_: E,
                H_: H,
                B_: B,
                J_: J
            },
            "symbols": symbols_
        },
        f
    )


print(f"\n\nJ = \n{pretty(J, use_unicode=True)}\n")
```
This returns the following:
```powershell
f_0 at equilibrium:
r⋅(-Q⋅λ⋅sin(2⋅ɸₓ - ψ) + 2⋅ω⋅ω₀)
───────────────────────────────
       2⋅Q⋅sin(ɸₕ - ɸₓ)


D =
⎡                    λ⋅sin(2⋅ɸₓ - ψ)    ω₀                          r⋅(Q⋅λ⋅sin(2⋅ɸₓ - ψ) + 2⋅Q⋅λ⋅cos(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) - 2⋅ω⋅ω₀)   ⎤
⎢                    ─────────────── - ───                      ─────────────────────────────────────────────────────────────────⎥
⎢                          4⋅ω          2⋅Q                                             4⋅Q⋅ω⋅tan(ɸₕ - ɸₓ)                          ⎥
⎢                                                                                                                                ⎥
⎢    2⎛   2       ⎞                                                                                                             ⎥
⎢ Q⋅r ⋅⎝5⋅r ⋅β + 3⋅α⎠⋅tan(ɸₕ - ɸₓ) - Q⋅λ⋅sin(2⋅ɸₓ - ψ) + 2⋅ω⋅ω₀                              λ⋅sin(2⋅ɸₓ - ψ)    ω₀                     ⎥
⎢─────────────────────────────────────────────────────────────                       - ─────────────── - ───                     ⎥
⎣                    4⋅Q⋅r⋅ω⋅tan(ɸₕ - ɸₓ)                                                     4⋅ω           2⋅Q                     ⎦



E =
⎡ sin(ɸₕ - ɸₓ)     r⋅(-Q⋅λ⋅sin(2⋅ɸₓ - ψ) + 2⋅ω⋅ω₀)  ⎤
⎢ ────────────   ───────────────────────────────⎥
⎢     2⋅ω              4⋅Q⋅ω⋅tan(ɸₕ - ɸₓ)         ⎥
⎢                                               ⎥
⎢-cos(ɸₕ - ɸₓ)          λ⋅sin(2⋅ɸₓ - ψ)    ω₀     ⎥
⎢──────────────      - ─────────────── + ───    ⎥
⎣    2⋅r⋅ω                   4⋅ω           2⋅Q    ⎦



H(s) solved. Simplifying...

H =
⎡                                                                                                                                                                                                                                 ↪
⎢                                                                                                                                                                        2⋅Q⋅((4⋅Q⋅s⋅ω + Q⋅λ⋅sin(2⋅ɸₓ - ψ) + 2⋅ω⋅ω₀)⋅sin(ɸₕ - ɸₓ) ↪
⎢  ────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── ↪
⎢       2  4                                      2  4                      2               2  2                                     2  2                      2                2  2  2    2             2  2    2              2 ↪
⎢  - 5⋅Q ⋅r ⋅β⋅λ⋅sin(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) - 10⋅Q ⋅r ⋅β⋅λ⋅cos(2⋅ɸₓ - ψ)⋅tan (ɸₕ - ɸₓ) - 3⋅Q ⋅r ⋅α⋅λ⋅sin(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) - 6⋅Q ⋅r ⋅α⋅λ⋅cos(2⋅ɸₓ - ψ)⋅tan (ɸₕ - ɸₓ) + 16⋅Q ⋅s ⋅ω ⋅tan (ɸₕ - ɸₓ) - Q ⋅λ ⋅sin (2⋅ɸₓ - ψ)⋅tan  ↪
⎢                                                                                                                                                                                                                                 ↪
⎢                                                                                                                                                                                                                 ⎛     4      2  ↪
⎢                                                                                                                                                                                                                 ⎜5⋅Q⋅r ⋅β⋅sin ( ↪
⎢                                                                                                                                                                                                             2⋅Q⋅⎜────────────── ↪
⎢                                                                                                                                                                                                                 ⎝     cos(ɸₕ -  ↪
⎢──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── ↪
⎢  ⎛     2  4                                      2  4                      2               2  2                                     2  2                      2                2  2  2    2             2  2    2               ↪
⎣r⋅⎝- 5⋅Q ⋅r ⋅β⋅λ⋅sin(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) - 10⋅Q ⋅r ⋅β⋅λ⋅cos(2⋅ɸₓ - ψ)⋅tan (ɸₕ - ɸₓ) - 3⋅Q ⋅r ⋅α⋅λ⋅sin(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) - 6⋅Q ⋅r ⋅α⋅λ⋅cos(2⋅ɸₓ - ψ)⋅tan (ɸₕ - ɸₓ) + 16⋅Q ⋅s ⋅ω ⋅tan (ɸₕ - ɸₓ) - Q ⋅λ ⋅sin (2⋅ɸₓ - ψ)⋅tan ↪

↪                                                                                                                                                                                                                                 ↪
↪ ⋅tan(ɸₕ - ɸₓ) + (-Q⋅λ⋅sin(2⋅ɸₓ - ψ) - 2⋅Q⋅λ⋅cos(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) + 2⋅ω⋅ω₀)⋅cos(ɸₕ - ɸₓ))⋅tan(ɸₕ - ɸₓ)                                                                                                                     ↪
↪ ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── ↪
↪              2  2    2                2  2                                                  4                            2                               2       2                                                              ↪
↪ (ɸₕ - ɸₓ) + Q ⋅λ ⋅sin (2⋅ɸₓ - ψ) + 2⋅Q ⋅λ ⋅sin(2⋅ɸₓ - ψ)⋅cos(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) + 10⋅Q⋅r ⋅β⋅ω⋅ω₀⋅tan(ɸₕ - ɸₓ) + 6⋅Q⋅r ⋅α⋅ω⋅ω₀⋅tan(ɸₕ - ɸₓ) + 16⋅Q⋅s⋅ω ⋅ω₀⋅tan (ɸₕ - ɸₓ) - 4⋅Q⋅λ⋅ω⋅ω₀⋅sin(2⋅ɸₓ - ψ) - 4⋅Q⋅λ⋅ω⋅ω₀⋅cos(2⋅ɸₓ -  ↪
↪                                                                                                                                                                                                                                 ↪
↪                 2      2                                ⎞                                                                                                                                                                       ↪
↪ ɸₕ - ɸₓ)   3⋅Q⋅r ⋅α⋅sin (ɸₕ - ɸₓ)                       ⎟                                                                                                                                                                       ↪
↪ ──────── + ────────────────────── - 4⋅Q⋅s⋅ω⋅sin(ɸₕ - ɸₓ)⎟⋅tan(ɸₕ - ɸₓ)                                                                                                                                                          ↪
↪ ɸₓ)             cos(ɸₕ - ɸₓ)                            ⎠                                                                                                                                                                       ↪
↪ ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── ↪
↪ 2             2  2    2                2  2                                                  4                            2                               2       2                                                             ↪
↪  (ɸₕ - ɸₓ) + Q ⋅λ ⋅sin (2⋅ɸₓ - ψ) + 2⋅Q ⋅λ ⋅sin(2⋅ɸₓ - ψ)⋅cos(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) + 10⋅Q⋅r ⋅β⋅ω⋅ω₀⋅tan(ɸₕ - ɸₓ) + 6⋅Q⋅r ⋅α⋅ω⋅ω₀⋅tan(ɸₕ - ɸₓ) + 16⋅Q⋅s⋅ω ⋅ω₀⋅tan (ɸₕ - ɸₓ) - 4⋅Q⋅λ⋅ω⋅ω₀⋅sin(2⋅ɸₓ - ψ) - 4⋅Q⋅λ⋅ω⋅ω₀⋅cos(2⋅ɸₓ - ↪

↪                                                                                                                                                                                                                       ⎛         ↪
↪                                                                                                                                                                                                                 2⋅Q⋅r⋅⎝2⋅Q⋅s⋅λ⋅ ↪
↪ ───────────────────────────────────────────────────     ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── ↪
↪                      2   2    2               2   2        2  4                                      2  4                      2               2  2                                     2  2                      2             ↪
↪ ψ)⋅tan(ɸₕ - ɸₓ) + 4⋅ω ⋅ω₀ ⋅tan (ɸₕ - ɸₓ) + 4⋅ω ⋅ω₀      5⋅Q ⋅r ⋅β⋅λ⋅sin(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) + 10⋅Q ⋅r ⋅β⋅λ⋅cos(2⋅ɸₓ - ψ)⋅tan (ɸₕ - ɸₓ) + 3⋅Q ⋅r ⋅α⋅λ⋅sin(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) + 6⋅Q ⋅r ⋅α⋅λ⋅cos(2⋅ɸₓ - ψ)⋅tan (ɸₕ - ɸₓ) -  ↪
↪                                                                                                                                                                                                                                 ↪
↪                                                                                                                                                                                                                                 ↪
↪                                                                                                                                                                                                                                 ↪
↪                                                                                                                                                    2  4                                     2  2                                ↪
↪                                                                                                                                               - 5⋅Q ⋅r ⋅β⋅λ⋅sin(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) - 3⋅Q ⋅r ⋅α⋅λ⋅sin(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) ↪
↪ ─────────────────────────────────────────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── ↪
↪                       2   2    2               2   2⎞       2  4                                      2  4                      2               2  2                                     2  2                      2            ↪
↪  ψ)⋅tan(ɸₕ - ɸₓ) + 4⋅ω ⋅ω₀ ⋅tan (ɸₕ - ɸₓ) + 4⋅ω ⋅ω₀ ⎠  - 5⋅Q ⋅r ⋅β⋅λ⋅sin(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) - 10⋅Q ⋅r ⋅β⋅λ⋅cos(2⋅ɸₓ - ψ)⋅tan (ɸₕ - ɸₓ) - 3⋅Q ⋅r ⋅α⋅λ⋅sin(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) - 6⋅Q ⋅r ⋅α⋅λ⋅cos(2⋅ɸₓ - ψ)⋅tan (ɸₕ - ɸₓ) + ↪

↪                      2    2                2                                                 2                                                                  ⎞                                                               ↪
↪ ω⋅sin(2⋅ɸₓ - ψ) + Q⋅λ ⋅sin (2⋅ɸₓ - ψ) + Q⋅λ ⋅sin(2⋅ɸₓ - ψ)⋅cos(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) - 4⋅s⋅ω ⋅ω₀ - 2⋅λ⋅ω⋅ω₀⋅sin(2⋅ɸₓ - ψ) - 2⋅λ⋅ω⋅ω₀⋅cos(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ)⎠⋅tan(ɸₕ - ɸₓ)                                                  ↪
↪ ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── ↪
↪     2  2  2    2             2  2    2              2             2  2    2                2  2                                                  4                            2                               2       2         ↪
↪ 16⋅Q ⋅s ⋅ω ⋅tan (ɸₕ - ɸₓ) + Q ⋅λ ⋅sin (2⋅ɸₓ - ψ)⋅tan (ɸₕ - ɸₓ) - Q ⋅λ ⋅sin (2⋅ɸₓ - ψ) - 2⋅Q ⋅λ ⋅sin(2⋅ɸₓ - ψ)⋅cos(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) - 10⋅Q⋅r ⋅β⋅ω⋅ω₀⋅tan(ɸₕ - ɸₓ) - 6⋅Q⋅r ⋅α⋅ω⋅ω₀⋅tan(ɸₕ - ɸₓ) - 16⋅Q⋅s⋅ω ⋅ω₀⋅tan (ɸₕ - ɸₓ ↪
↪                                                                                                                                                                                                                                 ↪
↪                                                                                                                                                                                                                                 ↪
↪                                                                                                                                                                                                                                 ↪
↪     2  2    2                   4                            2                                                     2   2   ⎛     2                        2  2    2                    2                                    2   ↪
↪  + Q ⋅λ ⋅sin (2⋅ɸₓ - ψ) + 10⋅Q⋅r ⋅β⋅ω⋅ω₀⋅tan(ɸₕ - ɸₓ) + 6⋅Q⋅r ⋅α⋅ω⋅ω₀⋅tan(ɸₕ - ɸₓ) - 4⋅Q⋅λ⋅ω⋅ω₀⋅sin(2⋅ɸₓ - ψ) + 4⋅ω ⋅ω₀  + ⎝- 4⋅Q ⋅s⋅λ⋅ω⋅sin(2⋅ɸₓ - ψ) + Q ⋅λ ⋅sin (2⋅ɸₓ - ψ) + 8⋅Q⋅s⋅ω ⋅ω₀ - 4⋅Q⋅λ⋅ω⋅ω₀⋅sin(2⋅ɸₓ - ψ) + 4⋅ω ⋅ω ↪
↪ ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── ↪
↪      2  2  2    2             2  2    2              2             2  2    2                2  2                                                  4                            2                               2       2        ↪
↪  16⋅Q ⋅s ⋅ω ⋅tan (ɸₕ - ɸₓ) - Q ⋅λ ⋅sin (2⋅ɸₓ - ψ)⋅tan (ɸₕ - ɸₓ) + Q ⋅λ ⋅sin (2⋅ɸₓ - ψ) + 2⋅Q ⋅λ ⋅sin(2⋅ɸₓ - ψ)⋅cos(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) + 10⋅Q⋅r ⋅β⋅ω⋅ω₀⋅tan(ɸₕ - ɸₓ) + 6⋅Q⋅r ⋅α⋅ω⋅ω₀⋅tan(ɸₕ - ɸₓ) + 16⋅Q⋅s⋅ω ⋅ω₀⋅tan (ɸₕ - ɸ ↪

↪                                                                                                          ⎤
↪                                                                                                          ⎥
↪ ──────────────────────────────────────────────────────────────────────────────────────────────────────── ⎥
↪                                                                           2   2    2               2   2 ⎥
↪ ) + 4⋅Q⋅λ⋅ω⋅ω₀⋅sin(2⋅ɸₓ - ψ) + 4⋅Q⋅λ⋅ω⋅ω₀⋅cos(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) - 4⋅ω ⋅ω₀ ⋅tan (ɸₕ - ɸₓ) - 4⋅ω ⋅ω₀  ⎥
↪                                                                                                          ⎥
↪                                                                                                          ⎥
↪                                                                                                          ⎥
↪  2⎞    2                                                                                                 ⎥
↪ ₀ ⎠⋅tan (ɸₕ - ɸₓ)                                                                                        ⎥
↪ ─────────────────────────────────────────────────────────────────────────────────────────────────────────⎥
↪                                                                            2   2    2               2   2⎥
↪ ₓ) - 4⋅Q⋅λ⋅ω⋅ω₀⋅sin(2⋅ɸₓ - ψ) - 4⋅Q⋅λ⋅ω⋅ω₀⋅cos(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) + 4⋅ω ⋅ω₀ ⋅tan (ɸₕ - ɸₓ) + 4⋅ω ⋅ω₀ ⎦



B =
⎡0  0⎤
⎢    ⎥
⎣0  1⎦


J(s) solved. Simplifying...


J =
⎡                                                                                                                                                                                                                                 ↪
⎢                                                                                                                                          2⋅Q⋅(4⋅Q⋅s⋅ω⋅sin(ɸₕ - ɸₓ)⋅tan(ɸₕ - ɸₓ) + Q⋅λ⋅sin(ɸₕ - ɸₓ)⋅sin(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) - ↪
⎢  ────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── ↪
⎢       2  4                                      2  4                      2               2  2                                     2  2                      2                2  2  2    2             2  2    2              2 ↪
⎢  - 5⋅Q ⋅r ⋅β⋅λ⋅sin(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) - 10⋅Q ⋅r ⋅β⋅λ⋅cos(2⋅ɸₓ - ψ)⋅tan (ɸₕ - ɸₓ) - 3⋅Q ⋅r ⋅α⋅λ⋅sin(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) - 6⋅Q ⋅r ⋅α⋅λ⋅cos(2⋅ɸₓ - ψ)⋅tan (ɸₕ - ɸₓ) + 16⋅Q ⋅s ⋅ω ⋅tan (ɸₕ - ɸₓ) - Q ⋅λ ⋅sin (2⋅ɸₓ - ψ)⋅tan  ↪
⎢                                                                                                                                                                                                                                 ↪
⎢                                                                                                                                                                                                                         2 ⎛ 2 ⎛ ↪
⎢                                                                                                                                                                                                                      2⋅Q ⋅⎝r ⋅⎝ ↪
⎢──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── ↪
⎢  ⎛     2  4                                      2  4                      2               2  2                                     2  2                      2                2  2  2    2             2  2    2               ↪
⎣r⋅⎝- 5⋅Q ⋅r ⋅β⋅λ⋅sin(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) - 10⋅Q ⋅r ⋅β⋅λ⋅cos(2⋅ɸₓ - ψ)⋅tan (ɸₕ - ɸₓ) - 3⋅Q ⋅r ⋅α⋅λ⋅sin(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) - 6⋅Q ⋅r ⋅α⋅λ⋅cos(2⋅ɸₓ - ψ)⋅tan (ɸₕ - ɸₓ) + 16⋅Q ⋅s ⋅ω ⋅tan (ɸₕ - ɸₓ) - Q ⋅λ ⋅sin (2⋅ɸₓ - ψ)⋅tan ↪

↪                                                                                                                                                                                                                                 ↪
↪  2⋅Q⋅λ⋅sin(ɸₕ - ɸₓ)⋅cos(2⋅ɸₓ - ψ) - Q⋅λ⋅sin(2⋅ɸₓ - ψ)⋅cos(ɸₕ - ɸₓ) + 2⋅ω⋅ω₀⋅sin(ɸₕ - ɸₓ)⋅tan(ɸₕ - ɸₓ) + 2⋅ω⋅ω₀⋅cos(ɸₕ - ɸₓ))⋅tan(ɸₕ - ɸₓ)                                                                                       ↪
↪ ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── ↪
↪              2  2    2                2  2                                                  4                            2                               2       2                                                              ↪
↪ (ɸₕ - ɸₓ) + Q ⋅λ ⋅sin (2⋅ɸₓ - ψ) + 2⋅Q ⋅λ ⋅sin(2⋅ɸₓ - ψ)⋅cos(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) + 10⋅Q⋅r ⋅β⋅ω⋅ω₀⋅tan(ɸₕ - ɸₓ) + 6⋅Q⋅r ⋅α⋅ω⋅ω₀⋅tan(ɸₕ - ɸₓ) + 16⋅Q⋅s⋅ω ⋅ω₀⋅tan (ɸₕ - ɸₓ) - 4⋅Q⋅λ⋅ω⋅ω₀⋅sin(2⋅ɸₓ - ψ) - 4⋅Q⋅λ⋅ω⋅ω₀⋅cos(2⋅ɸₓ -  ↪
↪                                                                                                                                                                                                                                 ↪
↪    2        ⎞                                  ⎞    2                                                                                                                                                                           ↪
↪ 5⋅r ⋅β + 3⋅α⎠⋅sin(ɸₕ - ɸₓ) - 4⋅s⋅ω⋅cos(ɸₕ - ɸₓ)⎠⋅tan (ɸₕ - ɸₓ)                                                                                                                                                                  ↪
↪ ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── ↪
↪ 2             2  2    2                2  2                                                  4                            2                               2       2                                                             ↪
↪  (ɸₕ - ɸₓ) + Q ⋅λ ⋅sin (2⋅ɸₓ - ψ) + 2⋅Q ⋅λ ⋅sin(2⋅ɸₓ - ψ)⋅cos(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) + 10⋅Q⋅r ⋅β⋅ω⋅ω₀⋅tan(ɸₕ - ɸₓ) + 6⋅Q⋅r ⋅α⋅ω⋅ω₀⋅tan(ɸₕ - ɸₓ) + 16⋅Q⋅s⋅ω ⋅ω₀⋅tan (ɸₕ - ɸₓ) - 4⋅Q⋅λ⋅ω⋅ω₀⋅sin(2⋅ɸₓ - ψ) - 4⋅Q⋅λ⋅ω⋅ω₀⋅cos(2⋅ɸₓ - ↪

↪                                                                                                                                                                                                                       ⎛         ↪
↪                                                                                                                                                                                                                 2⋅Q⋅r⋅⎝-2⋅Q⋅s⋅λ ↪
↪ ───────────────────────────────────────────────────    ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── ↪
↪                      2   2    2               2   2         2  4                                      2  4                      2               2  2                                     2  2                      2            ↪
↪ ψ)⋅tan(ɸₕ - ɸₓ) + 4⋅ω ⋅ω₀ ⋅tan (ɸₕ - ɸₓ) + 4⋅ω ⋅ω₀     - 5⋅Q ⋅r ⋅β⋅λ⋅sin(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) - 10⋅Q ⋅r ⋅β⋅λ⋅cos(2⋅ɸₓ - ψ)⋅tan (ɸₕ - ɸₓ) - 3⋅Q ⋅r ⋅α⋅λ⋅sin(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) - 6⋅Q ⋅r ⋅α⋅λ⋅cos(2⋅ɸₓ - ψ)⋅tan (ɸₕ - ɸₓ) + ↪
↪                                                                                                                                                                                                                                 ↪
↪                                                                                                                          2  4                                     2  2                                     2                    ↪
↪                                                                                                                     - 5⋅Q ⋅r ⋅β⋅λ⋅sin(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) - 3⋅Q ⋅r ⋅α⋅λ⋅sin(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) - 4⋅Q ⋅s⋅λ⋅ω⋅sin(2⋅ɸₓ - ψ ↪
↪ ─────────────────────────────────────────────────────  ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── ↪
↪                       2   2    2               2   2⎞       2  4                                      2  4                      2               2  2                                     2  2                      2            ↪
↪  ψ)⋅tan(ɸₕ - ɸₓ) + 4⋅ω ⋅ω₀ ⋅tan (ɸₕ - ɸₓ) + 4⋅ω ⋅ω₀ ⎠  - 5⋅Q ⋅r ⋅β⋅λ⋅sin(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) - 10⋅Q ⋅r ⋅β⋅λ⋅cos(2⋅ɸₓ - ψ)⋅tan (ɸₕ - ɸₓ) - 3⋅Q ⋅r ⋅α⋅λ⋅sin(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) - 6⋅Q ⋅r ⋅α⋅λ⋅cos(2⋅ɸₓ - ψ)⋅tan (ɸₕ - ɸₓ) + ↪

↪                       2    2                2                                                 2                                                                  ⎞                                                              ↪
↪ ⋅ω⋅sin(2⋅ɸₓ - ψ) - Q⋅λ ⋅sin (2⋅ɸₓ - ψ) - Q⋅λ ⋅sin(2⋅ɸₓ - ψ)⋅cos(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) + 4⋅s⋅ω ⋅ω₀ + 2⋅λ⋅ω⋅ω₀⋅sin(2⋅ɸₓ - ψ) + 2⋅λ⋅ω⋅ω₀⋅cos(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ)⎠⋅tan(ɸₕ - ɸₓ)                                                 ↪
↪ ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── ↪
↪      2  2  2    2             2  2    2              2             2  2    2                2  2                                                  4                            2                               2       2        ↪
↪  16⋅Q ⋅s ⋅ω ⋅tan (ɸₕ - ɸₓ) - Q ⋅λ ⋅sin (2⋅ɸₓ - ψ)⋅tan (ɸₕ - ɸₓ) + Q ⋅λ ⋅sin (2⋅ɸₓ - ψ) + 2⋅Q ⋅λ ⋅sin(2⋅ɸₓ - ψ)⋅cos(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) + 10⋅Q⋅r ⋅β⋅ω⋅ω₀⋅tan(ɸₕ - ɸₓ) + 6⋅Q⋅r ⋅α⋅ω⋅ω₀⋅tan(ɸₕ - ɸₓ) + 16⋅Q⋅s⋅ω ⋅ω₀⋅tan (ɸₕ - ɸ ↪
↪                                                                                                                                                                                                                                 ↪
↪      2             2  2    2              2             2  2    2                   4                            2                              2       2                                        2                              ↪
↪ )⋅tan (ɸₕ - ɸₓ) + Q ⋅λ ⋅sin (2⋅ɸₓ - ψ)⋅tan (ɸₕ - ɸₓ) + Q ⋅λ ⋅sin (2⋅ɸₓ - ψ) + 10⋅Q⋅r ⋅β⋅ω⋅ω₀⋅tan(ɸₕ - ɸₓ) + 6⋅Q⋅r ⋅α⋅ω⋅ω₀⋅tan(ɸₕ - ɸₓ) + 8⋅Q⋅s⋅ω ⋅ω₀⋅tan (ɸₕ - ɸₓ) - 4⋅Q⋅λ⋅ω⋅ω₀⋅sin(2⋅ɸₓ - ψ)⋅tan (ɸₕ - ɸₓ) - 4⋅Q⋅λ⋅ω⋅ω₀⋅sin(2⋅ ↪
↪ ─────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── ↪
↪      2  2  2    2             2  2    2              2             2  2    2                2  2                                                  4                            2                               2       2        ↪
↪  16⋅Q ⋅s ⋅ω ⋅tan (ɸₕ - ɸₓ) - Q ⋅λ ⋅sin (2⋅ɸₓ - ψ)⋅tan (ɸₕ - ɸₓ) + Q ⋅λ ⋅sin (2⋅ɸₓ - ψ) + 2⋅Q ⋅λ ⋅sin(2⋅ɸₓ - ψ)⋅cos(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) + 10⋅Q⋅r ⋅β⋅ω⋅ω₀⋅tan(ɸₕ - ɸₓ) + 6⋅Q⋅r ⋅α⋅ω⋅ω₀⋅tan(ɸₕ - ɸₓ) + 16⋅Q⋅s⋅ω ⋅ω₀⋅tan (ɸₕ - ɸ ↪

↪                                                                                                          ⎤
↪                                                                                                          ⎥
↪ ─────────────────────────────────────────────────────────────────────────────────────────────────────────⎥
↪                                                                            2   2    2               2   2⎥
↪ ₓ) - 4⋅Q⋅λ⋅ω⋅ω₀⋅sin(2⋅ɸₓ - ψ) - 4⋅Q⋅λ⋅ω⋅ω₀⋅cos(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) + 4⋅ω ⋅ω₀ ⋅tan (ɸₕ - ɸₓ) + 4⋅ω ⋅ω₀ ⎥
↪                                                                                                          ⎥
↪              2   2    2               2   2                                                              ⎥
↪ ɸₓ - ψ) + 4⋅ω ⋅ω₀ ⋅tan (ɸₕ - ɸₓ) + 4⋅ω ⋅ω₀                                                               ⎥
↪ ─────────────────────────────────────────────────────────────────────────────────────────────────────────⎥
↪                                                                            2   2    2               2   2⎥
↪ ₓ) - 4⋅Q⋅λ⋅ω⋅ω₀⋅sin(2⋅ɸₓ - ψ) - 4⋅Q⋅λ⋅ω⋅ω₀⋅cos(2⋅ɸₓ - ψ)⋅tan(ɸₕ - ɸₓ) + 4⋅ω ⋅ω₀ ⋅tan (ɸₕ - ɸₓ) + 4⋅ω ⋅ω₀ ⎦
```

Finally, the results of the last scripts ([state_space_model.pickle](https://github.com/user-attachments/files/30549628/state_space_model.zip)) are used in the script returning the error ([allan_deviation.py](https://github.com/user-attachments/files/30549496/allan_deviation.py)):
```python
import pickle
from threading import Thread

from sympy import symbols, Symbol, I, pi, oo
from sympy.core.add import Add
from sympy.core.expr import Expr
from sympy.core.function import expand
from sympy.functions import sqrt, Abs, sin
from sympy.integrals import integrate
from sympy.simplify import simplify
from sympy.matrices import Matrix
from sympy.printing import pretty
from sympy.printing.numpy import NumPyPrinter


# Load system and symbols
with open("model_open_polar.pickle", "rb") as file:
    saved = pickle.load(file)

r_dot_ = saved["symbols"]["r_dot_"]
phi_x_dot_ = saved["symbols"]["phi_x_dot_"]
r_dot_eq = saved["system"][r_dot_]
phi_x_dot_eq = saved["system"][phi_x_dot_]

with open("state_space_model.pickle", "rb") as file:
    saved = pickle.load(file)

Q = saved["symbols"]["Q"]
omega_0 = saved["symbols"]["omega_0"]
f_0 = saved["symbols"]["f_0"]
D_ = saved["symbols"]['D']
E_ = saved["symbols"]['E']
H_ = saved["symbols"]['H']
B_ = saved["symbols"]['B']
J_ = saved["symbols"]['J']
f_0_sub = saved["model"][f_0]
D: Matrix = saved["model"][D_]
E: Matrix = saved["model"][E_]
H: Matrix = saved["model"][H_]
B: Matrix = saved["model"][B_]
J: Matrix = saved["model"][J_]

symbol_to_code_map = {
    saved["symbols"]["r"]: Symbol("r"),
    saved["symbols"]["r_"]: Symbol("r"),
    saved["symbols"]["phi_x"]: Symbol("phase"),
    saved["symbols"]["phi_x_"]: Symbol("phase"),
    saved["symbols"]["omega"]: Symbol("angular_frequency"),
    saved["symbols"]["t"]: Symbol("time"),
    saved["symbols"]["omega_0"]: Symbol("natural_frequency"),
    saved["symbols"]["Q"]: Symbol("quality_factor"),
    saved["symbols"]["lambda_"]: Symbol("pump"),
    saved["symbols"]["f_0"]: Symbol("drive"),
    saved["symbols"]["eta"]: Symbol("nonlinear_damping"),
    saved["symbols"]["alpha"]: Symbol("duffing"),
    saved["symbols"]["beta"]: Symbol("fifthorder"),
    saved["symbols"]["zeta"]: Symbol("seventhorder"),
    saved["symbols"]["psi"]: Symbol("phaseshift"),
    saved["symbols"]["phi_h"]: Symbol("drive_phase")
}

save_file = "allan_deviation"
save_objects = {
    "symbols": saved["symbols"],
    "code_map": symbol_to_code_map,
    "model": {}
}

# Calculate the PSD of the thermal noise
k_B, T, m = symbols("k_B T m", real=True, positive=True)
symbol_to_code_map.update({
    k_B: "BOLTZMANN_CONSTANT",
    T: "temperature",
    m: "mass"
})
k = m * omega_0**2
c = sqrt(k * m) / Q
PSD = 4 * c * k_B * T
save_objects["model"]["PSD"] = PSD


# Calculate PSD of the force phase perturbations
PSD_force_phase = 2 * PSD / (f_0**2 * k**2)
PSD_force_phase = simplify(PSD_force_phase.subs({f_0: f_0_sub}))
save_objects["model"]["PSD_force_phase"] = PSD_force_phase
print(f"\nS_{{ɸ_x|thm}} =\n{pretty(PSD_force_phase, use_unicode=True)}\n\n")


# Calculate PSD of the force amplitude perturbations
PSD_force_amplitude = simplify(2 * PSD / k**2)
save_objects["model"]["PSD_force_amplitude"] = PSD_force_amplitude
print(f"\n\nS_{{r_x|thm}} =\n{pretty(PSD_force_amplitude, use_unicode=True)}\n\n")


# Calculate PSD of displacement phase noise
f = symbols("f", real=True, positive=True)
symbol_to_code_map.update({
    f: "frequency"
})
J_im: Matrix = J.subs({saved["symbols"]["s"]: I * saved["symbols"]["omega"]})
PSD_displacement_phase = (Abs(J_im[1, 0])**2 * PSD_force_amplitude) + (Abs(J_im[1, 1])**2 * PSD_force_phase)
PSD_displacement_phase.subs({
    saved["symbols"]["omega"]: 2 * pi * f,
})
print(f"\n\nS_{{ɸ_x|disp}} solved. Simplifying...")
PSD_displacement_phase = simplify(PSD_displacement_phase)
save_objects["model"]["PSD_displacement_phase"] = PSD_displacement_phase
print(f"\n\nS_{{ɸ_x|disp}} =\n{pretty(PSD_displacement_phase, use_unicode=True)}\n\n")


# Load already calculated expressions
# with open(f"{save_file}_PSDDP.pickle", "rb") as file:
#     save_objects = pickle.load(file)
# PSD_displacement_phase = save_objects["model"]["PSD_displacement_phase"]
# print(f"\n\n{pretty(PSD_displacement_phase, use_unicode=True)}\n\n\n")
# f = symbols("f", real=True, positive=True)

tau = symbols("𝜏", real=True, positive=True)
symbol_to_code_map.update({
    tau: "averaging_time"
})

# Direct integration
# adev = sqrt(2 * integrate((PSD_displacement_phase * (sin(pi * f * tau)**4 / (pi * f * tau)**2)), (f, 0, oo)))

# Integrate term-by-term
integration_expr: Expr = expand(PSD_displacement_phase * (sin(pi * f * tau)**4 / (pi * f * tau)**2))
integrated_terms = [None for _ in range(len(integration_expr.args))]
integration_threads: list[Thread] = []
def integrate_term(term, index):
    simplified_term = simplify(term)
    integrated_term = integrate(simplified_term, (f, 0, oo))
    simplified_integration_term = simplify(integrated_term)
    integrated_terms[index] = simplified_integration_term
for i, term in enumerate(integration_expr.args):
    thread = Thread(target=integrate_term, args=(term, i,), daemon=True)
    thread.start()
    integration_threads.append(thread)
print("\n\nADEV integration threads started...")

for thread in integration_threads:
    thread.join()

adev = sqrt(2 * Add(*integrated_terms))
print(f"\n\nADEV solved. Simplifying...")
# adev = simplify(adev)

save_objects["model"]["adev"] = adev
with open(f"{save_file}_ADEV.pickle", "wb") as file:
    pickle.dump(save_objects, file)

print(f"\n\nADEV =\n{pretty(adev, use_unicode=True)}\n\n")
```
This returns the following:
```powershell
S_{ɸ_x|thm} =
                     2
       32⋅Q⋅T⋅k_B⋅sin (ɸₕ - ɸₓ)
──────────────────────────────────────
   2   3                             2
m⋅r ⋅ω₀ ⋅(Q⋅λ⋅sin(2⋅ɸₓ - ψ) - 2⋅ω⋅ω₀)


S_{r_x|thm} =
8⋅T⋅k_B
───────
      3
Q⋅m⋅ω₀


S_{ɸ_x|disp} =
<Removed since it makes the issue body too large for GitHub, see [allan_deviation_PSDDP.pickle](https://github.com/user-attachments/files/30549627/allan_deviation_PSDDP.zip) to get the expression and/or re-calculate it yourself>
```
The first case I mentioned initially used the 'Direct Integration' that is currently commented out and eventually got the error; the second case uses the term-by-term threaded method that errors on the `simplified_term = simplify(term)` line in the thread's function.

---

I'm just at a loss for what this issue could be since I don't see any major issues with my current symbol assumptions. I've attached the script files and the saved pickle results (ZIP wrapped so GitHub would accept the files) to this issue (see script section above) to save on computation time for anyone attempting to re-create and investigate this issue. (Note: I removed the inter-step save code from the `allan_deviation.py` script for clarity, however, I included the pickle file containing the saved PSD displacement phase object ([allan_deviation_PSDDP.pickle](https://github.com/user-attachments/files/30549627/allan_deviation_PSDDP.zip)) since I was using that to skip the first few steps in the script, which can be seen with the commented-out code to load from that file.)

---

### Other Details:
Windows 11 Pro 26200.8875

Python 3.14.2t
UV `pyproject.toml` file:
```TOML
[project]
name = "model-calculation"
version = "0.1.0"
requires-python = ">=3.14"
dependencies = [
    "sympy>=1.14,<1.15",
    "numpy>=2.4,<2.5",
    "scipy>=1.17.1,<1.18",
    "symengine>=0.14.1,<0.15",
    "matplotlib>=3.11.1",
]
```
(Note: I'm not currently using symengine for any of the calculations shown above)
