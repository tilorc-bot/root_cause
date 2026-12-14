# 23882: NameError: name 'DiracDelta' is not defined 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23882](https://github.com/sympy/sympy/issues/23882) |
| **State** | open |
| **Labels** | `solvers.nsolve` |
| **Opened** | 2022-08-06 |
| **Updated** | 2022-08-10 |

## Body

Hi, I'm trying to solve a system of non linear equations using nsolve but I'm getting the error: "NameError: name 'DiracDelta' is not defined". 
My system looks like this: [-1.0*L1*sign(w1) - 0.000372402509523096*L2 + 0.000282719584867486*w1 - 8.29824776255056e-5*w2 - 1.42821802659681e-5*w3, -1.0*L1*sign(w2) - 0.00011044441070965*L2 - 8.29824776255056e-5*w1 + 0.000158653547112664*w2 + 4.90524113497408e-5*w3, -1.0*L1*sign(w3) - 3.41954545009097e-5*L2 - 1.42821802659681e-5*w1 + 4.90524113497408e-5*w2 + 3.21469249289755e-5*w3, -1.0*Abs(w1) - 1.0*Abs(w2) - 1.0*Abs(w3) + 1, -0.000372402509523096*w1 - 0.00011044441070965*w2 - 3.41954545009097e-5*w3 + 0.000272402509523096]
and my nsolve call looks like: 
solution = sympy.nsolve(
    sysEquations, [Wspy, Wtlt, Wtip, Lm1, Lm2], [0.3, 0.3, 0.3, 0.5, 0.5]
)
- Thanks
