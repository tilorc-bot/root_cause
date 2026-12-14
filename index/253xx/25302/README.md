# 25302: `solve` does not finish with sympy > v1.6

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25302](https://github.com/sympy/sympy/issues/25302) |
| **State** | open |
| **Labels** | `Performance`, `solvers.linsolve`, `solvers.solve` |
| **Opened** | 2023-06-29 |
| **Updated** | 2023-06-29 |

## Body

My code does not terminate with any sympy version newer than v1.6 (tested on Python 3.9.0).

I am attaching it as a... not so minimal working example.
Context: The task is to express the dynamics of 3 stiffly connected point-masses (bascially a rigid body) in terms of Euler angles. For that, I need to `solve` the differential system of equations that results from the balance of angular momentum for the second-order derivatives of the Euler angles.
In v1.6, it finishes after ~100s on my machine, on more recent versions starting from v1.7, I couldn't get it to ever finish.

```
import sympy as sp
import time


def create_rot_mat(angle, axis: str):
    if axis == 'x':
        R = sp.Matrix(
            [
                [1, 0, 0],
                [0, sp.cos(angle), -sp.sin(angle)],
                [0, sp.sin(angle), sp.cos(angle)]
            ]
        )
    elif axis == 'y':
        R = sp.Matrix(
            [
                [sp.cos(angle), 0, sp.sin(angle)],
                [0, 1, 0],
                [-sp.sin(angle), 1, sp.cos(angle)]
            ]
        )

    elif axis == 'z':
        R = sp.Matrix(
            [
                [sp.cos(angle), -sp.sin(angle), 0],
                [sp.sin(angle), sp.cos(angle), 0],
                [0, 0, 1]
            ]
        )

    else:
        raise('\'axis\' has to be either \'x\', \'y\' or \'z\'.')

    return R


tic = time.time()
t = sp.symbols('t')

alpha = sp.Function('alpha')(t)
beta = sp.Function('beta')(t)
gamma = sp.Function('gamma')(t)

d_alpha = sp.diff(alpha, t)
d_beta = sp.diff(beta, t)
d_gamma = sp.diff(gamma, t)

q = sp.Matrix([alpha, beta, gamma])
q_d = sp.diff(q, t)
q_dd = sp.diff(q_d, t)

m, l, g, s = sp.symbols('m, l, g, s')

_I__R_1 = create_rot_mat(alpha, 'x') * create_rot_mat(beta, 'y') * create_rot_mat(gamma, 'z')

''' mass positions w.r.t. K0 in coords of K0 '''

tmp_mass_positions = [
    [[-l / 2],[0],[0]],
    [[l / 2],[0],[0]],
    [[0],[0],[-l]]
]

_0__0_r_1 = sp.Matrix([0, 0, -s])

_0__0_r = [sp.Matrix(pos) for pos in tmp_mass_positions]

_I__I_r = [_I__R_1 * (r - _0__0_r_1) for r in _0__0_r]

masses = [
    m/4,
    m/4,
    m/2
]

_0__0_r_com = 1 / sum(masses) * sum([r*m for r, m in zip(_0__0_r, masses)], sp.zeros(3, 1))

_I__I_r_com = _I__R_1 * (_0__0_r_com - _0__0_r_1)

_I__I_F_com = sum(masses) * sp.Matrix([0, 0, -g])

_I__I_theta = sp.zeros(3, 3)

for ik in range(3): # index ik replaces k
    for il in range(3): # index il replaces il
        for i in range(len(masses)): # index 1 just iterates over all point masses
            _I__I_theta[ik, il] = sp.flatten(masses[i]*_I__I_r[i].T*_I__I_r[i] if ik==il else [0])[0] - _I__I_r[i][ik] * _I__I_r[i][il]

_I__I_omega_1 = d_alpha * sp.Matrix([1, 0, 0]) + \
                d_beta * create_rot_mat(alpha, 'x') * sp.Matrix([0, 1, 0]) + \
                d_gamma * create_rot_mat(alpha, 'x') * create_rot_mat(beta, 'y') * sp.Matrix([0, 0, 1])

_I_tau = _I__I_r_com.cross(_I__I_F_com)

_I__I_L = _I__I_theta * _I__I_omega_1

eq = sp.Eq(
    sp.diff(_I__I_L, t)
    - _I_tau,
    sp.Matrix([0, 0, 0])
)

eq = sp.trigsimp(eq)

q_dd_expr = sp.solve(eq, q_dd)

toc = time.time()

print(f'ver {sp.__version__} of sympy: time elapsed until after solve: {toc-tic}s.')
```
