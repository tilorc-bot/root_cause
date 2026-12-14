# 17633: Sympy simplify() does not act just by having a variable multiplying some trigonometric expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17633](https://github.com/sympy/sympy/issues/17633) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2019-09-19 |
| **Updated** | 2019-09-22 |

## Body

Python3 version is 3.7.3-1
Sympy version is 1.3-2

I show an expression which is zero after simplifying. Then I just add a "-1" and the new expression is not simplified to "-1". I also observe that it is simplified to "-1" if "b" is either removed or substituted by any number. And this should not be necessary, it should work in any case.

So there is something about multiplications and additions/substractions that confuses sympy.simplify().

Here is the "ejemplo.py" code:

```
import sympy as sp

a,b = sp.symbols( 'a,b', real = True )

x = 4 * b * sp.sin(a) ** 3 - 3 * b * sp.sin(a) + b * sp.sin(3*a)

print('Before sp.simplify           :', x   )
y = sp.simplify(x)
print('After sp.simplify            :', y   )

print('')

print('Expression -1                :', x-1 )
z = sp.simplify(x - 1)
print('Effect of -1 over sp.simplify:', z   )

print('\nIf b is removed, -1 is obtained. But it should not be necessary')
x1 = 4 * sp.sin(a) ** 3 - 3 * sp.sin(a) + sp.sin(3*a) -1
x1 = sp.simplify(x1)
print('Expected output (removing)   :', x1 )

x2 = (x-1).subs({b:823910})
x2 = sp.simplify(x2)
print('Expected output (any subs)   :', x2 )
```

Code output:

```
Before sp.simplify           : 4*b*sin(a)**3 - 3*b*sin(a) + b*sin(3*a)
After sp.simplify            : 0

Expression -1                : 4*b*sin(a)**3 - 3*b*sin(a) + b*sin(3*a) - 1
Effect of -1 over sp.simplify: 4*b*sin(a)**3 - 3*b*sin(a) + b*sin(3*a) - 1

If b is removed, -1 is obtained. But it should not be necessary
Expected output (removing)   : -1
Expected output (any subs)   : -1


------------------
(program exited with code: 0)
Press return to continue
```

