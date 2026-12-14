# 22438: Problematic Expression Evaluation Plot Error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22438](https://github.com/sympy/sympy/issues/22438) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2021-11-06 |
| **Updated** | 2021-11-06 |

## Body

When trying to plot a function, Sympy gave the following message: 
```
UserWarning: The evaluation of the expression is problematic. We are trying a failback method that may still work. Please report this as a bug.
  'The evaluation of the expression is problematic. '
```

I was trying to plot a very complex function used to calculate far field radiation of a single electron in a plasma. Sympy is successfully able to derive some piecewise functions and perform an integration. However, when I try to plot the squared norm of the integration result is where I get the error. Note that Sympy is able to calculate the squared norm with no issues, it's only when plotting.

Code:
```
import sympy as sym
from sympy import Matrix, S, integrate, I
from sympy.plotting import plot
from sympy.physics.vector import cross, dot
from sympy.functions import exp

c_speed = 299792458 # speed of light
lambda_u = S(1)/100
k_u = (2 * sym.pi)/lambda_u
K_0 = S(2)/100
gamma_0 = 2
beta_0 = sym.sqrt(1 - S(1) / gamma_0**2)

t = sym.symbols('t')
t_start = (-2 * lambda_u) / c_speed
t_end = (3 * lambda_u) / c_speed

# transverse oscillation
x_of_t = sym.Piecewise( (((lambda_u * K_0) / (2 * sym.pi * gamma_0), sym.Or(t < t_start, t > t_end)) ),
                        (((lambda_u * K_0) / (2 * sym.pi * gamma_0) * sym.cos(k_u * c_speed * t)), sym.And(t_start <= t, t <= t_end)) )

# longitudinal position
z_of_t = sym.Piecewise( (beta_0 * c_speed * (t - t_start) + beta_0 * (1 - K_0**2 / (4 * beta_0 * gamma_0**2)) * c_speed * t_start - lambda_u * K_0**2 / (16 * sym.pi * beta_0 * gamma_0**2) * sym.cos(2 * k_u * c_speed * t_start), t < t_start),
                        (beta_0 * c_speed * (t - t_end) + beta_0 * (1 - K_0**2 / (4 * beta_0 * gamma_0 ** 2)) * c_speed * t_end - lambda_u * K_0**2 / (16 * sym.pi * beta_0 * gamma_0 ** 2) * sym.cos(2 * k_u * c_speed * t_end), t > t_end),
                        (beta_0 * (1 - K_0**2 / (4 * beta_0 * gamma_0 ** 2)) * c_speed * t - lambda_u * K_0**2 / (16 * sym.pi * beta_0 * gamma_0**2) * sym.cos(2 * k_u * c_speed * t), sym.And(t_start <= t, t <= t_end)) )

beta_x_of_t = sym.Piecewise( (0, sym.Or(t < t_start, t > t_end)),
                             ((-1 * K_0)/gamma_0 * sym.sin(k_u * c_speed * t), sym.And(t_start <= t, t <= t_end)) )

beta_z_of_t = sym.Piecewise( (beta_0, sym.Or(t < t_start, t > t_end)),
                             (beta_0 * (1 - K_0**2/ (4 * beta_0 * gamma_0**2)) + K_0**2 / (4 * beta_0 * gamma_0**2) * sym.sin(2 * k_u * c_speed * t), sym.And(t_start <= t, t <= t_end)) )

beta_xp_of_t = sym.diff(beta_x_of_t, t)

beta_zp_of_t = sym.diff(beta_z_of_t, t)

omega = sym.symbols('omega')
omega_max = k_u * c_speed * 2 * gamma_0**2
n = Matrix([(0, 0, 1)])
r = Matrix([(x_of_t, 0, z_of_t)])
beta = Matrix([(beta_x_of_t, 0, beta_z_of_t)])
betap = Matrix([(beta_xp_of_t, 0, beta_zp_of_t)])

rad = integrate(n.cross((n-beta).cross(betap)) / (1 - (beta.dot(n) ** 2)) * sym.exp(I * omega * (t - n.dot(r)/c_speed)), (omega, t_start, t_end))

norm_squared = rad.dot(rad)
plot(norm**2, (omega, 0, 1.5 * omega_max))
```

Full Error Traceback:
```
/usr/local/lib/python3.7/dist-packages/sympy/plotting/experimental_lambdify.py:188: UserWarning: The evaluation of the expression is problematic. We are trying a failback method that may still work. Please report this as a bug.
  'The evaluation of the expression is problematic. '
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
/usr/local/lib/python3.7/dist-packages/sympy/plotting/experimental_lambdify.py in __call__(self, args)
    169             #The result can be sympy.Float. Hence wrap it with complex type.
--> 170             result = complex(self.lambda_func(args))
    171             if abs(result.imag) > 1e-7 * abs(result):

19 frames
/usr/local/lib/python3.7/dist-packages/sympy/plotting/experimental_lambdify.py in __call__(self, *args, **kwargs)
    266     def __call__(self, *args, **kwargs):
--> 267         return self.lambda_func(*args, **kwargs)
    268 

<string> in <lambda>(x0)

/usr/local/lib/python3.7/dist-packages/sympy/core/expr.py in __complex__(self)
    354         re, im = result.as_real_imag()
--> 355         return complex(float(re), float(im))
    356 

/usr/local/lib/python3.7/dist-packages/sympy/core/expr.py in __float__(self)
    349             raise TypeError("can't convert complex to float")
--> 350         raise TypeError("can't convert expression to float")
    351 

TypeError: can't convert expression to float

During handling of the above exception, another exception occurred:

TypeError                                 Traceback (most recent call last)
/usr/local/lib/python3.7/dist-packages/sympy/plotting/experimental_lambdify.py in __call__(self, args)
    169             #The result can be sympy.Float. Hence wrap it with complex type.
--> 170             result = complex(self.lambda_func(args))
    171             if abs(result.imag) > 1e-7 * abs(result):

/usr/local/lib/python3.7/dist-packages/sympy/plotting/experimental_lambdify.py in __call__(self, *args, **kwargs)
    266     def __call__(self, *args, **kwargs):
--> 267         return self.lambda_func(*args, **kwargs)
    268 

<string> in <lambda>(x0)

/usr/local/lib/python3.7/dist-packages/sympy/core/expr.py in __float__(self)
    349             raise TypeError("can't convert complex to float")
--> 350         raise TypeError("can't convert expression to float")
    351 

TypeError: can't convert expression to float

During handling of the above exception, another exception occurred:

TypeError                                 Traceback (most recent call last)
<ipython-input-29-14865eb40cd5> in <module>()
----> 1 p3 = plot(norm_squared, (omega, 0, 1.5 * omega_max))

/usr/local/lib/python3.7/dist-packages/sympy/plotting/plot.py in plot(show, *args, **kwargs)
   1723     plots = Plot(*series, **kwargs)
   1724     if show:
-> 1725         plots.show()
   1726     return plots
   1727 

/usr/local/lib/python3.7/dist-packages/sympy/plotting/plot.py in show(self)
    217             self._backend.close()
    218         self._backend = self.backend(self)
--> 219         self._backend.show()
    220 
    221     def save(self, path):

/usr/local/lib/python3.7/dist-packages/sympy/plotting/plot.py in show(self)
   1399 
   1400     def show(self):
-> 1401         self.process_series()
   1402         #TODO after fixing https://github.com/ipython/ipython/issues/1255
   1403         # you can uncomment the next line and remove the pyplot.show() call

/usr/local/lib/python3.7/dist-packages/sympy/plotting/plot.py in process_series(self)
   1396             if isinstance(self.parent, PlotGrid):
   1397                 parent = self.parent.args[i]
-> 1398             self._process_series(series, ax, parent)
   1399 
   1400     def show(self):

/usr/local/lib/python3.7/dist-packages/sympy/plotting/plot.py in _process_series(self, series, ax, parent)
   1224             # Create the collections
   1225             if s.is_2Dline:
-> 1226                 collection = self.LineCollection(s.get_segments())
   1227                 ax.add_collection(collection)
   1228             elif s.is_contour:

/usr/local/lib/python3.7/dist-packages/sympy/plotting/plot.py in get_segments(self)
    693                     list_segments.append([p, q])
    694 
--> 695             f_start = f(self.start)
    696             f_end = f(self.end)
    697             sample(np.array([self.start, f_start]),

/usr/local/lib/python3.7/dist-packages/sympy/plotting/experimental_lambdify.py in __call__(self, args)
    181             if self.lambda_func == self.lambda_func_1:
    182                 self.lambda_func = self.lambda_func_2
--> 183                 return self.__call__(args)
    184 
    185             self.failure = True

/usr/local/lib/python3.7/dist-packages/sympy/plotting/experimental_lambdify.py in __call__(self, args)
    189                 'We are trying a failback method that may still work. '
    190                 'Please report this as a bug.')
--> 191             return self.__call__(args)
    192 
    193 

/usr/local/lib/python3.7/dist-packages/sympy/plotting/experimental_lambdify.py in __call__(self, args)
    177 
    178             if self.failure:
--> 179                 raise e
    180 
    181             if self.lambda_func == self.lambda_func_1:

/usr/local/lib/python3.7/dist-packages/sympy/plotting/experimental_lambdify.py in __call__(self, args)
    168         try:
    169             #The result can be sympy.Float. Hence wrap it with complex type.
--> 170             result = complex(self.lambda_func(args))
    171             if abs(result.imag) > 1e-7 * abs(result):
    172                 return None

/usr/local/lib/python3.7/dist-packages/sympy/plotting/experimental_lambdify.py in __call__(self, *args, **kwargs)
    265 
    266     def __call__(self, *args, **kwargs):
--> 267         return self.lambda_func(*args, **kwargs)
    268 
    269 

<string> in <lambda>(x0)

/usr/local/lib/python3.7/dist-packages/sympy/core/expr.py in __complex__(self)
    353         result = self.evalf()
    354         re, im = result.as_real_imag()
--> 355         return complex(float(re), float(im))
    356 
    357     @sympify_return([('other', 'Expr')], NotImplemented)

/usr/local/lib/python3.7/dist-packages/sympy/core/expr.py in __float__(self)
    348         if result.is_number and result.as_real_imag()[1]:
    349             raise TypeError("can't convert complex to float")
--> 350         raise TypeError("can't convert expression to float")
    351 
    352     def __complex__(self):

TypeError: can't convert expression to float
```
