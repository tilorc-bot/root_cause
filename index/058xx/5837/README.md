# 5837: Make a distinction between operations and their result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5837](https://github.com/sympy/sympy/issues/5837) |
| **State** | open |
| **Labels** | `Enhancement`, `core`, `imported` |
| **Opened** | 2011-10-16 |
| **Updated** | 2021-11-19 |

## Body

Supporting unevaluated operations like Mul(3, 4, evaluate=False) occasions a lot of headaches (for instance issue #5783 ). I think that the root cause of this is that we try to represent 2 very different concepts with a single class. 

So the idea would be to have a class OpMul representing the multiplication operation itself, IOW a "multiply" node in an abstract expression tree. When we write "3 * 4 = 12", "3 * 4" means the operation of multiplying 3 by 4, and the equation expresses that the result of the operation is 12. Note that "3 * 4" is a different operation from "4 * 3" or "6 * 2", even though they all have the same result, so we should have OpMul(3, 4) != OpMul(4, 3) != OpMul(6, 2) but OpMul(3, 4).result() == OpMul(4, 3).result() == OpMul(6, 2).result(). To generate "3 * 4 = 12", we could then do something like:
```
>>> op = OpMul(3, 4)
>>> print op, '=', op.result()
3 * 4 = 12
```
If we implement issue #4986 , the last statement could use Eqn(op, op.result()). (BTW, the distinction between Eq and Eqn is rather similar to that between Mul and OpMul)

Original issue for #5837: http://code.google.com/p/sympy/issues/detail?id=2738
Original author: https://code.google.com/u/101272611947379421629/
Referenced issues: #4986, #3373, #5783
Original owner: https://code.google.com/u/101272611947379421629/

