# 17918: Lambdify returns KeyError: 'Exp1' when  called with expression 'exp(1)'

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17918](https://github.com/sympy/sympy/issues/17918) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2019-11-18 |
| **Updated** | 2019-11-20 |

## Body

As said in the title, when you try to lambdify the expression `E`, lambdify returns KeyError: 'Exp1'. The problem is caused by line 74 in `_print_known_const`(in `pycode.py`). The line is 
`known = self.known_constants[expr.__class__.__name__]`
Here, ` self.known_constants` gives back this dictionnary `{'GoldenRatio': 'scipy.constants.golden_ratio', 'Pi': 'scipy.constants.pi', 'E': 'scipy.constants.e'}` where the value of _e_ (2.718281...) is stored to the `E` key. On the other hand, ` expr.__class__.__name__` returns `'Exp1'` which is not a key in the dictionnary, so lambdify is unable to convert the expression.

Example code;
```
import sympy

sympy.lambdify([],sympy.E)
```
Will return (I included the full Traceback just in case, but I think only the last 3 lines are important);
```
Traceback (most recent call last):

  File "<ipython-input-5-8461e832a799>", line 1, in <module>
    runfile('/Repertory/anaconda3/lib/python3.7/site-packages/sympy/printing/debugScript.py', wdir='/Repertory/anaconda3/lib/python3.7/site-packages/sympy/printing')

  File "/Repertory/anaconda3/lib/python3.7/site-packages/spyder_kernels/customize/spydercustomize.py", line 827, in runfile
    execfile(filename, namespace)

  File "/Repertory/anaconda3/lib/python3.7/site-packages/spyder_kernels/customize/spydercustomize.py", line 110, in execfile
    exec(compile(f.read(), filename, 'exec'), namespace)

  File "/Repertory/anaconda3/lib/python3.7/site-packages/sympy/printing/debugScript.py", line 11, in <module>
    sympy.lambdify([], sympy.E)

  File "/Repertory/anaconda3/lib/python3.7/site-packages/sympy/utilities/lambdify.py", line 767, in lambdify
    funcstr = funcprinter.doprint(funcname, args, expr)

  File "/Repertory/anaconda3/lib/python3.7/site-packages/sympy/utilities/lambdify.py", line 997, in doprint
    funcbody.append('return ({})'.format(self._exprrepr(expr)))

  File "/Repertory/anaconda3/lib/python3.7/site-packages/sympy/printing/codeprinter.py", line 100, in doprint
    lines = self._print(expr).splitlines()

  File "/Repertory/anaconda3/lib/python3.7/site-packages/sympy/printing/printer.py", line 287, in _print
    return getattr(self, printmethod)(expr, **kwargs)

  File "/Repertory/anaconda3/lib/python3.7/site-packages/sympy/printing/pycode.py", line 74, in _print_known_const
    known = self.known_constants[expr.__class__.__name__]

KeyError: 'Exp1'

```
