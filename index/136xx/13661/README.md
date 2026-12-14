# 13661: plot raises AttributeError: 'Abs' object has no attribute 'imag' in experimental_lambdify.py

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13661](https://github.com/sympy/sympy/issues/13661) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2017-12-02 |
| **Updated** | 2020-11-03 |

## Body

Hi,
I'm reporting this as the exception message asked me to do so but, as I do not understand the context well enough, cannot give a descriptive title.
This was sympy version 1.1.1 running inside jupyter
The version of the notebook server is: 5.1.0
The server is running on this version of Python:
Python 3.4.3 (default, Nov 17 2016, 01:08:31) 
[GCC 4.8.4]

The line in my code that causes the exception is wrong - it asks for a plot of f but it should be cs.  When I correct the line it works and outputs the plot.

import sympy as sp
f, cs, ls, cp, lp, rs, rp = sp.symbols('f, cs, ls, cp, lp, rs, rp')
w = 2 * 3.14 * f
zcs = 1 / (w * cs * 1j)
zls = w * ls * 1j
zcp = 1 / (w * cp * 1j)
zlp = w * lp * 1j
ys = 1 / (zcs + zls)
ycp = 1 / zcp
ylp = 1 / zlp
yrp = 1 / rp
yt = ycp + ylp + ys + yrp
zt = 1 / yt
zf = rs + zt

zoff = zf.subs({
    f:20e6,
#    cs:361e-12,
    ls:473e-9,
    cp:1211e-12,
    lp:126e-9,
    rs:2.5,
    rp:300
})

sp.plot(abs(zoff), (f, 1e-12, 1e-11))  # causes bug

/usr/local/lib/python3.4/dist-packages/sympy/plotting/experimental_lambdify.py:232: UserWarning: The evaluation of the expression is problematic. We are trying a failback method that may still work. Please report this as a bug.
  warnings.warn('The evaluation of the expression is'

---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
/usr/local/lib/python3.4/dist-packages/sympy/plotting/experimental_lambdify.py in __call__(self, args)
    193             #The result can be sympy.Float. Hence wrap it with complex type.
--> 194             result = complex(self.lambda_func(args))
    195             if abs(result.imag) > 1e-7 * abs(result):

/usr/local/lib/python3.4/dist-packages/sympy/core/expr.py in __complex__(self)
    243         re, im = result.as_real_imag()
--> 244         return complex(float(re), float(im))
    245 

/usr/local/lib/python3.4/dist-packages/sympy/core/expr.py in __float__(self)
    238             raise TypeError("can't convert complex to float")
--> 239         raise TypeError("can't convert expression to float")
    240 

TypeError: can't convert expression to float

During handling of the above exception, another exception occurred:

AttributeError                            Traceback (most recent call last)
<ipython-input-4-5d689944ddf5> in <module>()
     27 #dlp = sp.diff(zoff, f)
     28 #sp.plot(abs(dlp), (f, 10e6, 20e6))
---> 29 sp.plot(abs(zoff), (f, 1e-12, 1e-11))  # causes bug
     30 #sp.plot(abs(zoff), (cs, 1e-12, 1e-11))
     31 #sp.plot(abs(zoff), (f, 10e6, 20e6))

/usr/local/lib/python3.4/dist-packages/sympy/plotting/plot.py in plot(*args, **kwargs)
   1293     plots = Plot(*series, **kwargs)
   1294     if show:
-> 1295         plots.show()
   1296     return plots
   1297 

/usr/local/lib/python3.4/dist-packages/sympy/plotting/plot.py in show(self)
    194             self._backend.close()
    195         self._backend = self.backend(self)
--> 196         self._backend.show()
    197 
    198     def save(self, path):

/usr/local/lib/python3.4/dist-packages/sympy/plotting/plot.py in show(self)
   1027 
   1028     def show(self):
-> 1029         self.process_series()
   1030         #TODO after fixing https://github.com/ipython/ipython/issues/1255
   1031         # you can uncomment the next line and remove the pyplot.show() call

/usr/local/lib/python3.4/dist-packages/sympy/plotting/plot.py in process_series(self)
    906             # Create the collections
    907             if s.is_2Dline:
--> 908                 collection = self.LineCollection(s.get_segments())
    909                 self.ax.add_collection(collection)
    910             elif s.is_contour:

/usr/local/lib/python3.4/dist-packages/sympy/plotting/plot.py in get_segments(self)
    512                     list_segments.append([p, q])
    513 
--> 514             f_start = f(self.start)
    515             f_end = f(self.end)
    516             sample([self.start, f_start], [self.end, f_end], 0)

/usr/local/lib/python3.4/dist-packages/sympy/plotting/experimental_lambdify.py in __call__(self, args)
    233                         ' problematic. We are trying a failback method'
    234                         ' that may still work. Please report this as a bug.')
--> 235                 if abs(result.imag) > 1e-7 * abs(result):
    236                     return None
    237                 else:

AttributeError: 'Abs' object has no attribute 'imag'


