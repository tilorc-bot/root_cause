# 25787: Validate the musculotendon dynamics equations in `MusculotendonBase` class

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25787](https://github.com/sympy/sympy/issues/25787) |
| **State** | open |
| **Labels** | `CZI: Codegen/Biomech`, `physics.biomechanics` |
| **Opened** | 2023-10-12 |
| **Updated** | 2023-10-12 |

## Body

The `sympy.physics.biomechanics` module is now public. This module adds functionality for modelling activation dynamics and musculotendons using the equations described in [De Groote et al., 2016](https://link.springer.com/article/10.1007/s10439-016-1591-9). The [supplementary material for this paper](https://link.springer.com/article/10.1007/s10439-016-1591-9#SecESM1) provides extra description about how the equations can be derived and implemented for different types of musculotendon formulation (NOTE: I found multiple mistakes in their derivation so the supplementary material requires very careful reading and working through to ensure that these aren't copied forward).

In implementing `sympy.physics.biomechanics` the module code was implemented using the supplementary material while the tests code was implemented by hand-deriving the equations using just the original paper. The resulting two approaches resulting in matching equation, however, we can't be fully confident in the implementation until these are tested numerically.

To fully validate the implementations, more extensive testing is required by using all musculotendon formulations in numerical simulations. My suggestion would be to conduct simple forward simulation and also solve simple optimal control problems and sanity check the results. The results could also be compared against OpenSim as the De Groote et al. (2016) musculotendon models are also implemented there.
