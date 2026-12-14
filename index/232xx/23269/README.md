# 23269: KanesMethod cannot distinguish if a Body is Particle or RigidBody

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23269](https://github.com/sympy/sympy/issues/23269) |
| **State** | open |
| **Labels** | `physics.mechanics` |
| **Opened** | 2022-03-22 |
| **Updated** | 2022-09-23 |

## Body

I am using `sympy==1.10` with `python==3.9`.

I am deriving the equation of motion of my system using KanesMethod and Body objects, and some of them represent `Particle`s and the others `RigidBody`:

```
particle = Body('p', mass=..., frame=..., masscenter=...)
body = Body('b', mass=..., frame=..., masscenter=..., central_inertia=...)

KM = KanesMethod(...)
KM.kanes_equations([particle, body], [...])
```

But the problem is, [`KanesMethod._form_frstar()`](https://github.com/sympy/sympy/blob/37c7a4e7599ae60db3e12012097c175777db2254/sympy/physics/mechanics/kane.py#L338) tries to refer to `body.central_inertia` even though the `body` is a `Particle`. 

It is because the function uses [`isinstance(body, RigidBody)`](https://github.com/sympy/sympy/blob/37c7a4e7599ae60db3e12012097c175777db2254/sympy/physics/mechanics/kane.py#L382) to determine if a `body` is an instance of `RigidBody` or `Particle`. Since [`Body`](https://github.com/sympy/sympy/blob/37c7a4e7599ae60db3e12012097c175777db2254/sympy/physics/mechanics/body.py#L10) class itself inherits both `RigidBody` and `Particle`, both `isinstance(body, RigidBody)` and `isinstance(body, Particle)` are always `true` no matter if it means to represent a `Particle` or `RigidBody`.
(It seems that the same code is being used in [`get_partial_velocity()`](https://github.com/sympy/sympy/blob/37c7a4e7599ae60db3e12012097c175777db2254/sympy/physics/mechanics/kane.py#L362), too.)

Could you review the issue? If I am using the class in a wrong way, please let me know!
