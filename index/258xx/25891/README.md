# 25891: Deprecate pyglet plotting module?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25891](https://github.com/sympy/sympy/issues/25891) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2023-11-09 |
| **Updated** | 2023-11-09 |

## Body

Is the pyglet plotting module useful? It predates the current plotting module, and isn't in the default namespace.

For me, I don't know if it has *ever* worked on Mac. I just tried it, using the pyglet package from conda-forge, and it caused Python to segfault:

```
>>> from sympy.plotting.pygletplot import PygletPlot
>>> from sympy.abc import x
>>> PygletPlot(x)
[0]: x, 'mode=cartesian'
>>> 2023-11-09 16:12:51.389 python[51007:896206] *** Terminating app due to uncaught exception 'NSInternalInconsistencyException', reason: 'NSWindow drag regions should only be invalidated on the Main Thread!'
*** First throw call stack:
(
	0   CoreFoundation                      0x00007ff8093736f3 __exceptionPreprocess + 242
	1   libobjc.A.dylib                     0x00007ff8090d38bb objc_exception_throw + 48
	2   CoreFoundation                      0x00007ff80939bfd6 -[NSException raise] + 9
	3   AppKit                              0x00007ff80bd59064 -[NSWindow(NSWindow_Theme) _postWindowNeedsToResetDragMarginsUnlessPostingDisabled] + 321
	4   AppKit                              0x00007ff80bd45014 -[NSWindow _initContent:styleMask:backing:defer:contentView:] + 1288
	5   AppKit                              0x00007ff80bd44b06 -[NSWindow initWithContentRect:styleMask:backing:defer:] + 42
	6   libffi.8.dylib                      0x0000000106920d92 ffi_call_unix64 + 82
	7   ???                                 0x0000700006947830 0x0 + 123145412704304
)
libc++abi: terminating with uncaught exception of type NSException
Abort trap: 6
```

This is after supposedly "fixing" it back in https://github.com/sympy/sympy/pull/16513. Although the pyglet tests do pass for me, but they do everything except try to display the plot.

I also asked about this back in 2018 https://groups.google.com/g/sympy/c/VN3lSNZ0kOw/m/O9TVBeyXAAAJ 

I wonder if it's worth keeping around. It adds complexity to the codebase to have an optional dependency that depends on things like graphics drivers. And I'm not sure if it adds anything that can't be done by the existing plotting module. Maybe some 3d plotting?

It's also used as the default for preview() (#8276), which is a bad user experience in my experience. 
