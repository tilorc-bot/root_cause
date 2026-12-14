# 19658: [feature request] solver that returns solution with conditions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19658](https://github.com/sympy/sympy/issues/19658) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2020-06-28 |
| **Updated** | 2020-06-30 |

## Body

Given the following code:

```
import sympy

def main():
    x = sympy.Symbol('x')
    a = sympy.Symbol('a')
    b = sympy.Symbol('b')
    c = sympy.Symbol('c')
    d = sympy.Symbol('d')
    e = sympy.Symbol('e')

    fx = (a*x ** 2 + b*x + c) / (d*x + e)
    print(fx)
    sol = sympy.solve(fx, x)
    print(sol)

if __name__ == "__main__":
    main()

```
I get 

```
(a*x**2 + b*x + c)/(d*x + e)
[(-b + sqrt(-4*a*c + b**2))/(2*a), -(b + sqrt(-4*a*c + b**2))/(2*a)]
```

But I should should get 3 solutions, not just two, as the equation is still solvable if a == 0.0 (and won't be for the above solutions)

```
(0.0*x^2 + b*x + c)/(d*x + e) = 0

(b*x + c)/(d*x + e) = 0

(b*x)/(d*x + e)  = -c/(d*x + e)

b*x = -c

x = -c/b
```

Wolfram alpha confirms this:

https://www.wolframalpha.com/input/?i=solve+%28ax%5E2+%2B+bx+%2B+c%29%2F%28x*d+%2B+e%29


