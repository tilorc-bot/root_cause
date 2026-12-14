# 19315: lambdify with multiple variables and numpy linspaces?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19315](https://github.com/sympy/sympy/issues/19315) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2020-05-14 |
| **Updated** | 2020-05-15 |

## Body

Hi! When I execute the following code, I get a result with shape (101,) instead (101,101) as I expect. What's wrong ? It works fine with just 1 variable. I tried using array(range_array) but i get the same result

`expr = 2*x**2+3*y+1
expr_lbda = lambdify((x, y), expr, 'numpy')
range_array_x = np.linspace(-10,10,101)
range_array_y = np.linspace(-5,5,101)
expr_array = expr_lbda(range_array_0, range_array_1)
print(expr_array.shape)`
