# 25164: Quantum library cannot displays cannot be converted to pdf with nbconvert

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25164](https://github.com/sympy/sympy/issues/25164) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-05-23 |
| **Updated** | 2023-06-13 |

## Body

Doing the following in a python notebook:

Cell 1:

```
import sympy as smp
from sympy.physics import quantum as qtm
from IPython.display import display, Math
smp.init_session()
```


Cell 2:


```
H = qtm.KetBase('H')
V = qtm.KetBase('V')
display(Math(r'\ket{\varphi} = ' +smp.latex(H + V)))
```


then export to pdf with nbconvert I get the following error

```
! Undefined control sequence.
l.424     $\displaystyle \ket
                             {\varphi} = {\left|H\right\rangle } + {\left|V\...

? 
! Emergency stop.
l.424 
      
No pages of output.
Transcript written on notebook.log.
```


Any help on this?

