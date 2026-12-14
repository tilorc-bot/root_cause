# 24256: Reorganizing the body classes

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24256](https://github.com/sympy/sympy/issues/24256) |
| **State** | open |
| **Labels** | `physics.mechanics` |
| **Opened** | 2022-11-14 |
| **Updated** | 2024-02-26 |

## Body

This issue is coupled to the experimental mechanics development described in #24234. Feel free to comment down below and suggest improvements or even discuss a different approach.

## Issue
The current implementation of the body classes follows the structure, where we have a `RigidBody` and a `Particle` class, which are both inherited by a `Body` class. This `Body` class can then be used to represent either a `Particle` or a `RigidBody`. The advantage of this `Body` class is that it has a same interface for both types of bodies, e.g. it has a `frame`. This `Body` class is used in the joints framework, as that requires a body to have a `frame` and a `Particle` does not have a `frame`. However there a several problems with this current implementation:
- In physics this inheritance is seen in the opposite way, a `RigidBody` and a `Particle` (also called a point mass` are both types of bodies.
- Double inheritance of two fully functional classes is messy.
- There are several compatibility problems, due to the fact that you have to handle a `Particle`, `RigidBody` and a `Body` differently. `Body` is not compatible with for example `KanesMethod` #23269 (note that these problems can be fixed).

## Solution
A more logical structure would be an abstract body class, called `BodyBase`, from which both `Particle` and `RigidBody` inherit. This removes duplicated code, makes sure that they use the same interface and is also more logical from a physics point of view. The problem of a `Particle` not being compatible with the joints framework can be solved using the intermediate frames of the joints.

## Implementation
The implementation of this reorganization in planned to be done in multiple PRs:
- [x] Update the bodies structure: `BodyBase`, `Particle(BodyBase)`, `RigidBody(BodyBase)` (#24238)
- [x] Implement compatibility of `Particle` and `RigidBody` with `Joint` (#24550, #24699)
- [x] Deprecate `Body`
- [ ]  Enhance bodies functionality:
  - [ ] Implement BodyBase.add_point and BodyBase.get_point
  - [ ] Implement RigidBody.as_thin_rod
