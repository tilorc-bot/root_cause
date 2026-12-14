# 6676: preview() and os.system does not work under Windows

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6676](https://github.com/sympy/sympy/issues/6676) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `plotting`, `printing` |
| **Opened** | 2012-12-29 |
| **Updated** | 2021-11-19 |

## Body

```
Following problems with sympy.printing.preview() running on Windows 7:
(1) import pexpect does not work.  It is not used and can be commented out, 
(2) os.system returns an error code 1 and the following messages:
  ! Undefined control sequence.
  <*> c:\users
              \ken
  No pages of output.
  The system cannot find the path specified.  
Proposed fix: Replace the os.system calls with sp.call and add:  import subprocess as sp.
(3) The preview window flickers.  Change the window loop as shown here by adding two lines and disabling the final win.flip() command.

            win.dispatch_events()  # Added
            win.flip()             # Added
            while not win.has_exit:
                win.dispatch_events()
                # win.flip()

See the attached update to the sympy.printing.preview.py file that works under Windows renamed to keep it separate for now. Item 1 is operating system independent and probably item 3.  Item 2 is os dependent, in fact matplotlib.animation.py also has a similar problem with "from subprocess import Popen, PIPE", namely, Popen being replaced by sp.call under Windows working. 

I'm running Windows 7, Python 2.7.3 and pyglet-1.1.4

Issues 872 and 977 are related.
```

Original issue for #6676: http://code.google.com/p/sympy/issues/detail?id=3577
Original author: https://code.google.com/u/100657146190920512386/

