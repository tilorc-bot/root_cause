# 6863: Broken pipe when invoke solve() or nsolve()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6863](https://github.com/sympy/sympy/issues/6863) |
| **State** | open |
| **Labels** | `Bug`, `Uncategorised`, `imported` |
| **Opened** | 2013-04-18 |
| **Updated** | 2019-04-18 |

## Body

```
$apt-cache policy python-sympy 
python-sympy:
  Installed: 0.7.1.rc1-3
...

I need to solve a complicated equation with just one symbolic variable. However, I always get the following error:

Exception in thread Thread-1:
Traceback (most recent call last):
  File "/usr/lib/python2.7/threading.py", line 552, in __bootstrap_inner
    self.run()
  File "/usr/lib/python2.7/dist-packages/spyderlib/widgets/externalshell/monitor.py", line 588, in run
    already_pickled=True)
  File "/usr/lib/python2.7/dist-packages/spyderlib/utils/bsdsocket.py", line 24, in write_packet
    sock.send(struct.pack("l", len(sent_data)) + sent_data)
error: [Errno 32] Broken pipe
```

Original issue for #6863: http://code.google.com/p/sympy/issues/detail?id=3764
Original author: https://code.google.com/u/107276335916617337339/

