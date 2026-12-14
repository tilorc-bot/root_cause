# 15680: Replace pyglet as the default viewer in the preview() function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15680](https://github.com/sympy/sympy/issues/15680) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2018-12-20 |
| **Updated** | 2023-11-09 |

## Body

Right now preview() by default uses pyglet to show the image. I think it would be better to have a more portable default. Some possibilities are the `PIL` `show` function, which opens the image in the default image viewer for the platform, or using `matplotlib.imshow`. Probably both should be supported and the default would try each until it finds the best one that works. We can leave the pyglet viewer there, but not as the default. 
