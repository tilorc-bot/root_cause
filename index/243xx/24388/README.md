# 24388: Possible copyrighted image in the Beam docs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24388](https://github.com/sympy/sympy/issues/24388) |
| **State** | open |
| **Labels** | `Documentation`, `physics.continuum_mechanics` |
| **Opened** | 2022-12-14 |
| **Updated** | 2023-02-10 |

## Body

I just noticed this image:

![image](https://user-images.githubusercontent.com/276007/207676282-f0729afc-b154-4cec-84dd-936e179566f1.png)

from:

https://docs.sympy.org/latest/modules/physics/continuum_mechanics/beam.html#sympy.physics.continuum_mechanics.beam.Beam.plot_ild_moment

It looks like a typical image from a text book and thus could possibly be a copyright violation in our docs.

The PR is https://github.com/sympy/sympy/pull/21810 and there seems to be no discussion over the use of the image.

The second issue is that it is a bitmap image instead of vector (e.g. svg).

This image should likely be removed unless the copyright can be verified.

cc @ishanaj @Psycho-Pirate 
