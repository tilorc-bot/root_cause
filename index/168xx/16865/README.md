# 16865: Recursion error when trying to make an executable using sympy, pyintaller

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16865](https://github.com/sympy/sympy/issues/16865) |
| **State** | open |
| **Labels** | `external` |
| **Opened** | 2019-05-20 |
| **Updated** | 2020-02-05 |

## Body

I recently made a project using sympy, specifically using expand, Poly, and Symbol. After tireless debugging I figured out that when trying to make an executable from a program that uses sympy with pyinstaller --onefile file.py, the following error occurs: 

Processing pre-safe import module hook six.moves
RecursionError: maximum recursion depth exceeded while calling a Python object

This can be observed by simply writing a script with the following: 
import sympy 

and then try to convert it to an executable using pyinstaller --onefile file.py

These errors were also observed when using Nuitka and py2exe. I also tried sys.setrecurssionlimit(verylargenumber) with the same errors. I am able to create a .exe with 11 different modules that all work fine, except sympy. 

My program heavily relies on sympy and hope I can implement or create a workaround. The specific function within my program that sympy is used is attached. 

Python version: 3.7, virtual environment using PyCharm 2018:2.4 x64
sympy version: 3.4 

```
import sympy as spy
import control as c

"""
Convert string input of G_s and D_s to a transfer function 
"""
def sym2transfer(G_s, D_s):
    def sym2mat(expr):
        if 's' not in expr:
            # coefficient
            return [float(eval(expr))]

        # expanding
        expanded = spy.expand(expr)
        # getting coefficients
        sym_mat = spy.Poly(expanded).coeffs()

        # getting expanded coefficients
        sym_dict = expanded.as_coefficients_dict()

        # adding zeros for lower order coeff

        num_dict = {}
        # converting current keys to strings
        for key in sym_dict.keys():
            num_dict.setdefault(str(key), sym_dict[key])

        # try declaring that value in the mat_dict, if it does exist great, if it doesnt = 0.
        mat_dict = {}
        # trying up to 10th order polynomial
        for n in range(0, 10):
            try:
                mat_dict[n] = (num_dict['s**' + str(n)])
            except:
                mat_dict[n] = 0

        # special cases of s and 1.
        try:
            mat_dict[1] = num_dict['s']
        except:
            mat_dict[1] = 0

        try:
            mat_dict[0] = num_dict['1']
        except:
            mat_dict[0] = 0

        # iterating backwards through mat_dict, appending values
        mat = []
        for n in range(9, -1, -1):
            mat.append(float(mat_dict[n]))

        return mat

    def get_T(G_s, D_s):
        # applying D_s to G_s, initializing resultant T_s
        T_s = ["(" + G_s[0] + ')*(' + D_s[0] + ")", "(" + G_s[1] + ')*(' + D_s[1] + ")"]
        # initializing T
        T = {}
        # converting:
        T['num'] = sym2mat(T_s[0])
        T['den'] = sym2mat(T_s[1])

        transfer = c.tf(T['num'], T['den'])
        return transfer

    # executing

    # init s symbol
    s = spy.Symbol('s')

    # execute
    T = get_T(G_s, D_s)

    return T

"""
Specific example:
G_s list, G_s[0] is num, G_s[1] is den 
"""

G_s = ["s**2","(s+3)*(s+8)"]
D_s = ["(s+9)","(s**3)+(s*2)+3"]

T = sym2transfer(G_s,D_s)
print(T)
```

