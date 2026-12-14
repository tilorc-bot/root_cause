# 24700: Lambdify not respecting modules priority with Integrals (Bug?)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24700](https://github.com/sympy/sympy/issues/24700) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2023-02-10 |
| **Updated** | 2023-02-10 |

## Body

I just found that Lambdify ignores the order or priority of the modules. 

Here is a quick example:
```python
# Custom integral method
def alternativeIntegral(*args):
    return 1

f1 = sp.lambdify(k, sp.Integral(m**2, (m, 0, k)), 
                modules=[{'Integral': alternativeIntegral}, 'numpy'])
f2 = sp.lambdify(k, sp.Integral(m**2, (m, 0, k)), 
                modules=[{'Integral': alternativeIntegral}, 'numpy', 'scipy'])

(f1(1), f2(1))
```

The result of this is: 
`> (1, 0.33333333333333337)`

However, as I understand, `lambdify` should be using the custom method in both cases as it is given before the `scipy` module. 


