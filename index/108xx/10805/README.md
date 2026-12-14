# 10805: sympify shouldn't use eval

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10805](https://github.com/sympy/sympy/issues/10805) |
| **State** | open |
| **Labels** | `core.sympify`, `parsing`, `priority: high` |
| **Opened** | 2016-03-12 |
| **Updated** | 2022-02-26 |

## Body

I think `sympy` shoudl be made safer for untrusted input, as discussed in the comments on [this stackoverflow issue](http://stackoverflow.com/q/35929640/4414003). Since `sympy` uses `eval` under the hood, it's vulnerable to attacks. There's really no reason to allow attribute access, etc, which leads to vulnerabilities like [these](http://nedbatchelder.com/blog/201206/eval_really_is_dangerous.html). I'd love a safer sympy that I could really use with foreign input. 

