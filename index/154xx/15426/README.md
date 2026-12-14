# 15426: Max(...).rewrite(Piecewise) incoherence with indexed symbol.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15426](https://github.com/sympy/sympy/issues/15426) |
| **State** | open |
| **Labels** | `codegen` |
| **Opened** | 2018-10-24 |
| **Updated** | 2019-01-30 |

## Body

Hi,
While generating code for differentiated expression containing ```Max``` function with rewrite as Piecewise (see attached file [aa_t5.py.zip](https://github.com/sympy/sympy/files/2511437/aa_t5.py.zip)), the test found in ```is_real``` is incoherent with indexed symbol :
```python
class Max(MinMaxBase, Application):
    ...
    def _eval_rewrite_as_Piecewise(self, *args):
        is_real = all(i.is_real for i in args)
        if is_real:
            return _minmax_as_Piecewise('>=', *args)
```
Indeed, while index must be integer for indexed symbol, in this case test ```is_real``` is always ```False``` and the call of ```_minmax_as_Piecewise``` does not append.

If I surcharge, the ```Max``` function with following code, it works :
```python
class Max(sympy.Max):

    def _eval_rewrite_as_Piecewise(self, *args):
        is_real = True # all(i.is_real for i in args)
        if is_real:
            return _minmax_as_Piecewise('>=', *args)
```
How can I write a test where indexed symbol can be seen as real ?

Best regards,
Bertrand M.
