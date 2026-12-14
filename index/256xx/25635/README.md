# 25635: Planner on future implementations in the State Space Class

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25635](https://github.com/sympy/sympy/issues/25635) |
| **State** | open |
| **Labels** | `GSoC`, `physics.control` |
| **Opened** | 2023-09-06 |
| **Updated** | 2026-02-08 |

## Body

As the upcoming week will be my last working week for `GSoC` I believe I won't have the time to complete all of these tasks, so I am documenting them here.
The design of the state space class is completed and will be subjected to reviews in the upcoming week https://github.com/sympy/sympy/pull/25473 .

- [ ] Solve examples mentioned in https://github.com/sympy/sympy/issues/25502 and add them to the `control_problems` file . The required functionality is already supported in the pull request.
- [ ] Add a symbolic solver (and a numeric solver if required) with the help of the ODE module to solve `x' = Ax + Bu` form.

Make the class more feature rich - 

- [ ] Read about Laub's or Horner's method to evaluate system transfer function at complex frequency. This will be the equivalent of `eval_frequency` for Transfer Functions.
- [ ] Add Feedback interconnection between 2 state space LTI systems.
- [ ] Other features can be picked up on comparison with `MATLAB` and `python-control`.

