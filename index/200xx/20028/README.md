# 20028: Provide a way to establish Newton's Law of Universal Gravitation among particles and rigid bodies

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20028](https://github.com/sympy/sympy/issues/20028) |
| **State** | open |
| **Labels** | `physics.mechanics` |
| **Opened** | 2020-09-01 |
| **Updated** | 2022-04-13 |

## Body

ref issue #20020

@moorepants, I had this in mind

I was thinking that mechanics\particle.py should have a function to calculate gravitational force of a particle w.r.t to another particle so that if user wishes to calculate for just 2 particle system he could do it directly (scalar value).
And have a similar function in class particle to calculate gravitational potential of the particle at a specified distance.
