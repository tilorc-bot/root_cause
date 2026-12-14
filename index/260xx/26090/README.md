# 26090: Overriding functions in lambdify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26090](https://github.com/sympy/sympy/issues/26090) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2024-01-17 |
| **Updated** | 2024-01-18 |

## Body

Hi,

I'm trying to override some functions in lambdify.
The documentation talk about priorization but this doesn't work very well.

Here a working example of my problem :

```python
import numpy as np
import sympy as sm

#some custom func to find max
def cmax(x,y, *args):
    if len(args)>0:
        assert all([isinstance(v, np.ndarray) for v in [x, y, *args]])
        M = np.vstack([ v.ravel() for v in [x, y, *args]])
        return np.amax(M,axis=0)
    elif isinstance(x, np.ndarray) and isinstance(y, np.ndarray):
        return np.where(x>y,x,y)
    elif (isinstance(x, float) or isinstance(x, int))  and isinstance(y, np.ndarray):
        x = x*np.ones(y.shape)
        return np.where(x>y,x,y)
    elif isinstance(x, np.ndarray) and (isinstance(y, float) or isinstance(y, int)):
        y = y*np.ones(x.shape)
        return np.where(x>y,x,y)
    elif (isinstance(x, float) or isinstance(x, int)) and isinstance(y, float) or isinstance(y, int):
        return max(x,y)
    else:
        raise RuntimeError

def create_func(expr,lib):
    symbs = list(expr.free_symbols)
    names = [e.name for e in symbs]
    s = sorted(zip(names,symbs))
    names, symbs = zip(*s)
    return sm.lambdify(symbs,expr, modules=lib), names

#here the expression
expr = sm.sympify('max(a,b)')

# test without explicit call to numpy
func_without_numpy, names = create_func(expr, lib=[{'max':cmax}])

# test with explicit call to numpy
func_with_numpy, names = create_func(expr, lib=[{'max':cmax}, 'numpy'])

print('='*40)
print(f"{func_without_numpy.__doc__}")
print('='*40)
print(f"{func_with_numpy.__doc__}")
print('='*40)

# test value
values = {
    'a' : 4,
    # 'a' : np.array([1,2]),
    'b' : np.array([3,1]),
}

result_without_numpy = func_without_numpy(**values)
print(result_without_numpy)

result_with_numpy = func_with_numpy(**values)
print(result_with_numpy)
```

There is an error with the function created with the numpy module.

I think this behaviour is relatively new because a similar code work well in 2021-2022 (sympy>=1.7.1).


