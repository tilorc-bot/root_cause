# 26212: GSoC Ideas for sympy Control Systems

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26212](https://github.com/sympy/sympy/issues/26212) |
| **State** | open |
| **Labels** | `physics.control` |
| **Opened** | 2024-02-11 |
| **Updated** | 2025-12-02 |

## Body

Having come across multiple students interested in contributing and eventually proposing for the control module project, I am opening up this tracker. 
The target here to discuss about potential ideas with interested mentors and making it easy for newcomers to directly land on the sub ideas through links of Issues/Prs. Ideally a contributor should try to work on improving atleast a couple of these ideas.

1. **Extend previous work of the `StateSpace` Model** - 
https://github.com/sympy/sympy/issues/25635

2. **Adding the Discrete Time Model** - 
Allow the argument `dt` to create a discrete time model following the completion of continuous time model. We need to support this for both `Transfer Function` model and `State Space` model.

3.  **Revamp old plots** - 
https://github.com/sympy/sympy/issues/25304 
All the plots that were implemented previously use `numpy` and `matplotlib`. The numerical methods used should be replaced by symbolic methods.  

4. **Complete new plots** - 
https://github.com/sympy/sympy/pull/25251
https://github.com/sympy/sympy/pull/25575

5. **Expanding the Functionality and existing API** -
https://github.com/sympy/sympy/issues/26163
https://github.com/sympy/sympy/issues/26162
https://github.com/sympy/sympy/issues/26161
https://github.com/sympy/sympy/issues/25347
https://github.com/sympy/sympy/issues/25236

6. **Bugs to burn down**
https://github.com/sympy/sympy/issues/26160
https://github.com/sympy/sympy/issues/25326
