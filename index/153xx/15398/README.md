# 15398: Slow Integer Matrix Powers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15398](https://github.com/sympy/sympy/issues/15398) |
| **State** | open |
| **Labels** | `Performance`, `matrices` |
| **Opened** | 2018-10-17 |
| **Updated** | 2018-10-18 |

## Body

Is this expected behavior for SymPy? I'm wondering if there's some inefficiency lurking in the code.

```python
from sympy import Matrix

Q = Matrix([[0,0,1,0,2,0],[0,0,0,1,0,0],[1,0,0,1,0,2],[0,2,1,0,0,0],[1,0,0,0,0,0],[0,0,1
,0,0,0]])

r = Matrix([1,0,0,0,0,0])

p = (Q**1048576*r).norm(1)
```

Change `p = (Q**1048576*r).norm(1)` to `p = (Q**1048575*r).norm(1)` and the speed appears to be identical, which is not the expected behavior. It should be noticeably slower given the binary expansions `1048576 == int('100000000000000000000',2)` and `1048575 == int('11111111111111111111',2)`. This expected behavior is observed in Ruby.

It's also worth noting that Python 3 appears to be substantially slower for large matrix powers of integer matrices than the corresponding Ruby code, much more so than is typically seen.

For example, compare:

```ruby
require 'matrix'

Q = Matrix[[0,0,1,0,2,0],
           [0,0,0,1,0,0],
           [1,0,0,1,0,2],
           [0,2,1,0,0,0],
           [1,0,0,0,0,0],
           [0,0,1,0,0,0]]

r = Vector[1,0,0,0,0,0]

p = (Q**10000000*r).sum
```

and

```python
from sympy import Matrix

Q = Matrix([[0,0,1,0,2,0],[0,0,0,1,0,0],[1,0,0,1,0,2],[0,2,1,0,0,0],[1,0,0,0,0,0],[0,0,1,0,0,0]])

r = Matrix([1,0,0,0,0,0])

p = (Q**10000000*r).norm(1)
```

The Ruby version takes 6 seconds on my workstation; the Python 3 version 230 seconds.
