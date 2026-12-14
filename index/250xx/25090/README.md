# 25090: Sympy does not want to show plots at all

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25090](https://github.com/sympy/sympy/issues/25090) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-04-26 |
| **Updated** | 2023-05-01 |

## Body

I am on linux and install from pip on python3.11

```py
from sympy import Abs, Eq, plot_implicit
from sympy.abc import x, y

plot_implicit(Eq(x+Abs(x), y+Abs(y)), (x, -20, 20), (y, -20, 20)) # Does not show anything, terminal stays blank but process does not finish?
plot_implicit(Eq(x+Abs(x), y+Abs(y)), (x, -20, 20), (y, -20, 20), show=True) # Aborts
```

When it aborts:
```
This application failed to start because no Qt platform plugin could be initialized. Reinstalling the application may fix this problem.

Available platform plugins are: eglfs, linuxfb, wayland-egl, offscreen, minimal, vnc, minimalegl, wayland, vkkhrdisplay, xcb.

Aborted
```

I tried some things from the internet but now it aborts with:
```
qt.qpa.plugin: Could not load the Qt platform plugin "xcb" in "" even though it was found.
This application failed to start because no Qt platform plugin could be initialized. Reinstalling the application may fix this problem.

Available platform plugins are: eglfs, linuxfb, wayland-egl, offscreen, minimal, vnc, minimalegl, wayland, vkkhrdisplay, xcb.

Aborted
```
