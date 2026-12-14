# 27910: ask is fundamentally incapable of always detecting inconsistent assumptions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27910](https://github.com/sympy/sympy/issues/27910) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2025-04-07 |
| **Updated** | 2025-04-08 |

## Body

It isn't too difficult to come up with cases where `ask` gives True, False, or None when it should raise an inconsistent assumption exception. For example:

```python
from sympy import ask, Q, pi

# pi**3 is a transcendental number so Q.algebraic(pi**3) is False

print(ask(True, Q.algebraic(pi**3))) # True
print(ask(False, Q.algebraic(pi**3))) # False
print(ask(Q.zero(x), Q.algebraic(pi**3))) # None
```
Also see: https://github.com/sympy/sympy/issues/27865

---

I believe satask is fundamental incapable of always detecting inconsistent assumptions.

Ultimately, satask is a function designed to determine whether some mathematical statements are True or False. We teach it about math by giving it [a set of rules](https://github.com/sympy/sympy/blob/master/sympy/assumptions/sathandlers.py). But this set of rules is incomplete — there will always be rules that are true that are not in our set of rules.

If we were super careful about it, we might be able to create a complete set of rules for some fragment of math. To be sure our rules were complete, we could prove that they were using something like [Lean](https://en.wikipedia.org/wiki/Lean_(proof_assistant)) or [Rocq](https://en.wikipedia.org/wiki/Rocq). This wouldn't be super practical because there would be time consuming and there would be large limits to the kinds of questions we could ask.

Another approach would be to make the sat solver understand 3-valued logic — [it's possible to transform 3-valued logic problems into 2-valued logic ones](https://cstheory.stackexchange.com/questions/25474/three-valued-logic-solver. ). This would slow things down quite a lot though — we would need to replace every variable with two variables and an additional clause. Perhaps there are more efficient ways to do this?

Maybe we can just give on guaranteeing that we will always detect inconsistent assumptions. If so, we should probably add a disclaimer in the documentation mentioning that the inconsistent assumptions exception is not always raised when there are inconsistent assumptions and True/False/None may be wrongly returned instead. 

Or we could look in to alternative approaches to assumption systems. There are a few papers about how Maple's assumption system works and it's possible to look the code for it and even use a debugger on it. I'm not entirely sure what guarantees there are on Maple's assumption system though. 
