# 17114: Integrals slower with assumptions on variables

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17114](https://github.com/sympy/sympy/issues/17114) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2019-06-27 |
| **Updated** | 2019-06-29 |

## Body

After #17093 
```
test_issue_14782 - Took 30.243 seconds
test_issue_7161 - Took 37.741 seconds
test_issue_11876 - Took 67.013 seconds
test_W4 - Took 32.775 seconds
test_W5 - Took 37.324 seconds
test_W3 - Took 37.335 seconds
```

All these are pretty simple integrals with numerical bounds, which did not show up among the slowest tests before this.

Looking at 
```
def test_issue_14782():
    f = sqrt(-x**2 + 1)*(-x**2 + x)
    assert integrate(f, [x, -1, 1]) == - pi / 8
    assert integrate(f, [x, 0, 1]) == S(1) / 3 - pi / 16
```
it is the second integral that takes long time. In fact, all integrals, except W4, has one bound that is 0. Maybe that is a clue.

W4 is rewritten to 
![image](https://user-images.githubusercontent.com/8114497/60259334-51d7d280-98d7-11e9-99c0-967ab97eb699.png)
which avoid any further integration. Removing the abs leads to a very fast (and correct) result.

Any ideas @smichr ?
