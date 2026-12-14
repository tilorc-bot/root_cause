# 11900: pi.evalf value in sympy docs-tutorial

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11900](https://github.com/sympy/sympy/issues/11900) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2016-12-04 |
| **Updated** | 2019-03-13 |

## Body

![pi_sympy](https://cloud.githubusercontent.com/assets/7712241/20865241/dc728eca-ba32-11e6-807e-d10641d2ac62.png)

But doing the following in SymPy I get
```
>>> pi.evalf(100)
3.141592653589793238462643383279502884197169399375105820974944592307816406286208998628034825342117068
```

the value of `pi.evalf(100)` misses one point **8** at the end of it in the pdf docs tutorial in the `evalf`  (2.4.3) section.

[Edit]: The above is a (limited) screenshot from my pdf-reader of sympy docs.
