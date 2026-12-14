# 27293: Solver freezes on `S('4*sin(316801 * t)').equals(S('4*sin(316800 * t)'))`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27293](https://github.com/sympy/sympy/issues/27293) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2024-11-21 |
| **Updated** | 2024-12-03 |

## Body

Evaluating following freezes the runtime in sympy
```python
from sympy import *

expr1 = S('4*sin(316801 * t)')
expr2 = S('4*sin(316800 * t)')

expr1.equals(expr2)
```

I profiled it using [pprofile](https://pypi.org/project/pprofile/) and attaching the output

<details>
<summary>Click to see the full python script used to profile.</summary>

```python
from sympy import S
import pprofile, cProfile, datetime, signal

import os


def profileit(line=True):
    """Decorator to Profile a function. Use qcachegrind or kcachegrind to visualize.

    Args:
        line (bool, optional): If true, generates stats for each LOC. Use qcachegrind or kcachegrind to visualize. Defaults to True.
    """

    def inner(func):
        print("profiler registered to %s" % func.__name__)

        def wrapper(*args, **kwargs):
            prof = pprofile.Profile() if line else cProfile.Profile()
            start_time_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print("profiling %s at %s" %( func.__name__, start_time_str ))
            try:
                retval = prof.runcall(func, *args, **kwargs)
            except:
                retval = None
                pass
            out_file_name = os.path.join(
                os.curdir,
                ("cachegrind.out." if line else "")
                + func.__name__
                + start_time_str
                + "--"
                + str(prof.total_time)
                + ".profile",
            )  # TODO Name the data file better
            prof.dump_stats(out_file_name)
            print("saved profiled data to %s" % out_file_name)
            return retval

        return wrapper

    return inner


class TimeoutException(Exception):
    pass


class ForceTimeout(object):
    def __init__(self, timeout_sec=None, on_timeout=None):
        if timeout_sec is None:
            raise ValueError("Timeout must be set")
        if not isinstance(timeout_sec, int):
            raise ValueError("Timeout must be an integer")
        if on_timeout is not None and not callable(on_timeout):
            raise ValueError("on_timeout must be a callable")
        self.timeout_sec = timeout_sec
        self.on_timeout = on_timeout

    @staticmethod
    def handler(signum, frame):
        raise TimeoutException()

    def __enter__(self):
        signal.signal(signal.SIGALRM, self.handler)
        signal.alarm(self.timeout_sec)
        print("timeout set")
        return self

    def __exit__(self, type, value, traceback):
        signal.signal(signal.SIGALRM, signal.SIG_DFL)
        signal.alarm(0)
        if isinstance(value, TimeoutException):
            print("timeout reached")
            if self.on_timeout is not None:
                self.on_timeout()
            return True
        return False


@profileit(line=1)
def main():
    expr1 = S("4*sin(316801 * t)")
    expr2 = S("4*sin(316800 * t)")
    with ForceTimeout(240):
        expr1.equals(expr2)


main()
```

</details>

## call graph ( time is in microseconds )
![Image](https://github.com/user-attachments/assets/99920389-f2ae-4fb0-aed0-839c714f063f)

