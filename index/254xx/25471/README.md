# 25471: Status of the Nyquist Frequency Plot

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25471](https://github.com/sympy/sympy/issues/25471) |
| **State** | open |
| **Labels** | `GSoC` |
| **Opened** | 2023-08-04 |
| **Updated** | 2023-08-07 |

## Body

As mentioned in my proposal, I have prepared an implementation for the Nyquist Plot sometime ago but haven't pushed polished code for it.
The implementation is as follows -
```
s = Symbol('s')
system = TransferFunction(2*s**2+5*s+1,(s**2+2*s+3),s)

w = Dummy('w',real = True)
repl = I*w
expr = system.to_expr()
w_expr = expr.subs({system.var: repl})
w_expr = w_expr.as_real_imag()
real_expr = w_expr[0]
imag_expr = w_expr[1]

real_points, imag_points = Parametric2DLineSeries(w_expr[0],w_expr[1],(w,0.01,100), nb_of_points = 1000,xscale = 'linear', adaptive= False).get_points()

plt.plot(real_points,imag_points,color='blue')
plt.plot(real_points,-imag_points,color='blue')
plt.axhline(y=0, color='black', linestyle='dotted',linewidth=1)
plt.axvline(x=0,color='black', linestyle='dotted',linewidth=1)
plt.xlabel('Real Axis')
plt.ylabel('Imaginary Axis')
plt.title(f'Nyquist Plot (Phase) of ${latex(system)}$', pad=20)
plt.show()
```
Plot - 
**Sympy**
![image](https://github.com/sympy/sympy/assets/90216905/e3532dd3-33ef-4380-9df9-62f2be87e3b3)

**MATLAB**
![image](https://github.com/sympy/sympy/assets/90216905/3dd986e0-a618-49f3-a792-7bc1aec2dfaf)

