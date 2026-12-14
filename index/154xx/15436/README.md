# 15436: isympy --auto-symbols and del symbol lead to inifinite recursion

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15436](https://github.com/sympy/sympy/issues/15436) |
| **State** | open |
| **Labels** | `IPython` |
| **Opened** | 2018-10-28 |
| **Updated** | 2019-01-30 |

## Body

### Steps to reproduce

1. Run `isympy --auto-symbols`
2. Use any undefined name to get auto-defined symbol
   `In [1]: A`
3. Try to delete symbol using `del A`
  `In [2]: del A`

### Expected behavior

Auto-defined symbol is deleted just like any other Python variable.

### Actual behavior

```
NameError                                 Traceback (most recent call last)
/usr/lib/python3.7/site-packages/IPython/core/interactiveshell.py in run_code(self, code_obj, result)
   2960                 #rprint('Running code', repr(code_obj)) # dbg
-> 2961                 exec(code_obj, self.user_global_ns, self.user_ns)
   2962             finally:

<ipython-input-2-2c33549ce991> in <module>()
----> 1 del A

NameError: name 'A' is not defined
```
Repeats again and again until RecursionError happens.

Full output: [isympy.log](https://github.com/sympy/sympy/files/2522946/isympy.log)

### Version information 

python: 3.7.1
python-sympy: 1.3
ipython: 6.5.0
