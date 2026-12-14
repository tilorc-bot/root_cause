# 19961: The adaptive plotting algorithm appears not consistent

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19961](https://github.com/sympy/sympy/issues/19961) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2020-08-14 |
| **Updated** | 2023-08-25 |

## Body

The following code

    from matplotlib.pyplot import rc_context
    from sympy import pi, plot, sin, sqrt, symbols
    a, t, w0 = symbols('a, t, omega_0')
    q = -26*sin(w0*t/2) + 13*sqrt(39)*sin(sqrt(39)*w0*t/13)/3
    display(q)
    with rc_context({'figure.figsize': (10, 2)}):
        nondimtime = {t:a/w0}
        plot(q.subs(nondimtime)/26, (a, 0, 60*pi), xlabel=r'$a=\omega_0t$')
        plot(q.subs(nondimtime),    (a, 0, 60*pi), xlabel=r'$a=\omega_0t$')
        nondimtime = {t:pi*a/w0}
        plot(q.subs(nondimtime),    (a, 0, 60*1.), xlabel=r'$a=\frac{\omega_0t}{\pi}$')

plots three times the same function but with different assumptions wrt scaling and when I run it in a Jupyter notebook i get

![image](https://user-images.githubusercontent.com/2244221/90235332-6cde0c80-de21-11ea-997c-90fe37da94fc.png)

1st plot: I normalize my function to `-1, 1` and I get a really smooth plot.
2nd plot: I plot the function with its own amplitude and I can see a slight jagginess, e.g, the maximum before `a=125`.
3rd plot: I normalize the abscissae with respect with π and the situation degenerates with respect to jagginess.

I expected a more consistent behavior from the adaptive algorithm.
