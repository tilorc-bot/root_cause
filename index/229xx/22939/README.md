# 22939: Array printer improvements

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22939](https://github.com/sympy/sympy/issues/22939) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2022-01-28 |
| **Updated** | 2022-04-02 |

## Body

~~Currently, N-dim array objects print as nested lists on a single line.~~

It would be nice to:
- ~~display the content in multiple line (like matrices do),~~ (pretty printer already does this)
- add the class constructor in the printer (so that the printed code can be executed as Python code).

In particular, make sure that for all array objects:
```python
eval(str(array)) == array
```
returns `True`, as well as
```python
type(eval(str(array))) == type(array)
```
