# 25304: Refactoring Control Plots: Replace Numerical methods with Algebraic methods as much as possible

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25304](https://github.com/sympy/sympy/issues/25304) |
| **State** | open |
| **Labels** | `GSoC`, `physics.control` |
| **Opened** | 2023-06-30 |
| **Updated** | 2025-10-07 |

## Body

I am opening this issue to address this [comment](https://github.com/sympy/sympy/pull/25251#issuecomment-1611894147). Right now all plots in the control module use numerical methods from `Numpy`.
I would be sending in small but frequent pull requests to replace the current methods with algebraic methods from `SymPy` under `GSOC 1.4` work. 

Plots - 

- [ ] Pole Zero : https://github.com/sympy/sympy/pull/25305
- [ ] Step Response
- [ ] Impulse Response
- [ ] Ramp Response
- [ ] Bode Magnitude
- [ ] Bode Phase 
- [ ] Nyquist Plot : https://github.com/sympy/sympy/issues/25471


Others are welcome to work on this too. Thanks !
