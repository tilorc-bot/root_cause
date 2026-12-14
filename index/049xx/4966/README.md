# 4966: plotting tests open Python rocket ship application in Mac OS X

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4966](https://github.com/sympy/sympy/issues/4966) |
| **State** | open |
| **Labels** | `Bug`, `Testing`, `imported`, `plotting` |
| **Opened** | 2010-03-20 |
| **Updated** | 2021-11-19 |

## Body

```
Whenever I run the test suite on my Mac OS X 10.6 machine, as soon as I get to the plotting tests, 
the Python rocket ship application (the one in 
/Library/Frameworks/Python.framework/Versions/2.6/Resources/Python.app in the default Mac OS 
X install) starts bouncing in the Dock, and keeps bouncing until the tests complete, at which point it 
quits.  No windows ever open, but it is really annoying nonetheless because it steals the keyboard 
focus whenever it happens, and if the tests run for long enough and the computer is idle, it causes 
the "beachball of death" to start spinning until you click on something else.  

Use of the -k option reveals that this happens with any test in test_plotting.py, though the program 
launches only once per test run.  

Do any Linux or Windows users have this problem?  I can see why it is happening, because plots 
open in that same rocket ship application, but it is really annoying and if it could somehow not be 
opened or opened in the background, it would be great.
```

Original issue for #4966: http://code.google.com/p/sympy/issues/detail?id=1867
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #5243
Original owner: https://code.google.com/u/asmeurer@gmail.com/

