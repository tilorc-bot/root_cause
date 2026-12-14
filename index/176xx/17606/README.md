# 17606: Permutations are getting comprehended inside NDArray

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17606](https://github.com/sympy/sympy/issues/17606) |
| **State** | open |
| **Labels** | `combinatorics`, `tensor` |
| **Opened** | 2019-09-11 |
| **Updated** | 2019-09-11 |

## Body

Array tries to comprehend Permutation as an iterable like below
```
from sympy import *
from sympy.combinatorics import *

Array([*CyclicGroup(4).generate()])
```
![image](https://user-images.githubusercontent.com/34944973/64669609-2f4c6300-d49d-11e9-93d4-5c6299b38b83.png)

But I see Matrix does not
```
Matrix([*CyclicGroup(4).generate()])
```
![image](https://user-images.githubusercontent.com/34944973/64669649-5a36b700-d49d-11e9-99b7-f4ea7917bea2.png)

I don't think that some objects should be represented like the first case, even if it is iterable.
Or maybe there can be some flag to specify, to control some objects like `Permutation` to be flattened or not, for better.
