# 25508: Wrap-up task list for the CZI Biomechanics project

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25508](https://github.com/sympy/sympy/issues/25508) |
| **State** | open |
| **Labels** | `CZI: Codegen/Biomech`, `physics.biomechanics`, `physics.mechanics` |
| **Opened** | 2023-08-14 |
| **Updated** | 2023-12-21 |

## Body

# General

- Review whether we should be using objects subclassed from Basic or not

# Merge in remaining functionality

- [x] Bugs
  - [x] (Open GitHub issues for these)
  - [x] Missing `cos(alpha_opt)` in rigid tendon musculotendon dynamics
  - [x] Use `FiberForceVelocityInverseDeGroote2016` in fiber state elastic tendon musculotendon dynamics.
- [x] https://github.com/sympy/sympy/pull/25400
- [x] https://github.com/sympy/sympy/pull/25424
- [x] `mechanics._geometry` -> `mechanics.geometry` (publicizing: #25510)
- [x] `mechanics._pathway` -> `mechanics.pathway` (publicizing: https://github.com/sympy/sympy/pull/25511)
- [x] `mechanics._actuator` -> `mechanics.actuator` https://github.com/sympy/sympy/pull/25518
- [x] Characteristic curves: https://github.com/brocksam/sympy-biomechanics/blob/main/biomechanics/curve.py
  - [x] https://github.com/sympy/sympy/pull/25441
    - [x] Check fdiff implementation: confirmed that differentiation with respect to a number still fails as expected. 
  - [x] https://github.com/sympy/sympy/pull/25509
  - [x] https://github.com/sympy/sympy/pull/25516
  - [x] https://github.com/sympy/sympy/pull/25519
  - [x] https://github.com/sympy/sympy/pull/25530
  - [x] https://github.com/sympy/sympy/pull/25539
  - [x] https://github.com/sympy/sympy/pull/25742
  - [x] https://github.com/sympy/sympy/pull/25549
  - [x] https://github.com/sympy/sympy/pull/25743
- [x] https://github.com/sympy/sympy/pull/25540
- [x] Activation models: https://github.com/brocksam/sympy-biomechanics/blob/main/biomechanics/activation.py
  - [x] https://github.com/sympy/sympy/pull/25548
  - [x] https://github.com/sympy/sympy/pull/25553
- [x] Musculotendon models: https://github.com/brocksam/sympy-biomechanics/blob/main/biomechanics/musculotendon.py
  - [x] https://github.com/sympy/sympy/pull/25567
- [x] Pathways
  - [x] ExtensorPathway: https://github.com/brocksam/sympy-biomechanics/blob/main/biomechanics/pathway.py
- [x] Remove type hints
  - [x] `mechanics.actuator` / `mechanics.tests.test_actuator`
  - [x] `mechanics.pathway` / `mechanics.tests.test_pathway`
  - [x] `mechanics.wrapping_geometry` / `mechanics.tests.test_wrapping_geometry`
  - [x] `biomechanics.curves` / `biomechanics.tests.test_curves`
- [ ] Musculotendon dynamics
  - [x] Rigid tendon
  - [x] Fiber length state (undamped elastic tendon)
  - [x] Tendon force state (undamped elastic tendon)
  - [ ] Fiber length state (damped elastic tendon)
  - [ ] Tendon force state (damped elastic tendon)
- [x] https://github.com/sympy/sympy/pull/25772
  - [x] Add release note: `physics.biomechanics`. Created a new module that acts to extend physics.mechanics with biomechanical modelling functionality.
  - [x] Add release note: `physics.biomechanics`. Implemented musculotendon characteristic curves for tendon and muscle fiber force-length and force-velocity relationships based on De Groote et al., 2016.
  - [x] Add release note: Implemented classes for modeling activation dynamics, including first-order activation dynamics based on De Groote et al., 2016.
  - [x] Add release note: Implemented class for modeling musculotendons with both rigid and elastic tendon musculotendon dynamics.
- [x] https://github.com/sympy/sympy/pull/25525
- [ ] https://github.com/sympy/sympy/issues/25787

### Other

- [x] https://github.com/sympy/sympy/pull/25560

# To-do requests

These should all be opened as issues if they don't get completely by 31/08/2023.

- [x] https://github.com/sympy/sympy/pull/25744
- [ ] Add `__str__` to biomechanical modeling components.
- [ ] Provide way to use set generalized speeds on `PathwayBase` classes.
- [ ] Add support for substitution, perhaps with `subs` kwargs on `to_loads` methods.
- [x] Refactor `rhs` method on `MusculotendonDeGroote2016` to return simplified RHS equations.
- [x] Introduce a `MusculotendonBase` class between `ForceActuator` and `MusculotendonDeGroote2016` as most musculotendon implementation will be generic to any musculotendon.
- [x] Add attributes to `MusculotendonDeGroote2016` for linking to the `...DeGroote2016` musculotendon curves, e.g. `MusculotendonDeGroote2016.curves.tendon_force_length = TendonForceLengthDeGroote2016` with `MusculotendonDeGroote2016.tendon_force_length` pointing to the musculotendon dynamics-specific instance.

# Unit test coverage

- [x] mechanics.actuator
- [x] mechanics.geometry
- [x] mechanics.pathway
- [x] mechanics.system
- [x] biomechanics.activation
- [x] biomechanics.curve
- [x] biomechanics.musculotendon

# Docstrings

- [x] mechanics.actuator
- [x] mechanics.geometry
- [x] mechanics.pathway
- [x] mechanics.system
- [x] biomechanics.activation
- [x] biomechanics.curve
- [x] biomechanics.musculotendon

# Create examples in documentation

- [x] Simple particle/point demonstrations of the different muscles with different pathways and wrapping geometries.
- [x] single arm pushing on a lever (simple steerer): https://github.com/brocksam/sympy-biomechanics/blob/main/examples/muscle_driven_steerer.py https://github.com/sympy/sympy/pull/25525

