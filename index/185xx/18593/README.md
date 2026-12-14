# 18593: Adding CGS units, or adding custom unit systems

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18593](https://github.com/sympy/sympy/issues/18593) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2020-02-06 |
| **Updated** | 2020-03-17 |

## Body

Sadly some fields do not use SI units.  Is there a way to define an alternative unit system, even with only basic functionality, in this case using cgs (centimeter, grams, seconds)?  For example, I'd like to use energy units of 'erg' (cm^2 g / s^2) instead of Joules.

I can define an erg by doing,
```
import sympy.physics.units as spu
erg = spu.cm * spu.cm * spu.g / spu.s / spu.s
```
but I don't want this to be reduced when combining with other units, for example when dividing an erg by cm^2, I want "erg / cm^2" not "g / s^2".

<img width="435" alt="Screen Shot 2020-02-06 at 1 56 39 PM" src="https://user-images.githubusercontent.com/3839265/73973701-b1c03e00-48e8-11ea-8f17-f4bb8f52b4c4.png">

