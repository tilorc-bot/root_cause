# 9461: Integration and Coordinate Transformation (Eg, Cartessian -> Polar Coordinates)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9461](https://github.com/sympy/sympy/issues/9461) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2015-06-02 |
| **Updated** | 2019-03-22 |

## Body

Disclaimer: I am not familiar with the computer algebra literature.
I do not know what has all been written, published, or theorized on this subject.
Thus, this comment has a high risk of betraying severe ignorance on my part.

Nonetheless:
SymPy fails to produce the correct answer for the following problem:

> > > from sympy import *
> > > integrate(2 \* exp(-sqrt(x *\* 2+y *\* 2))/(pi \* sqrt(x*\* 2+y *\* 2)),(x,0,oo),(y,0,oo))
> > > TypeError: Invalid NaN comparison

After running for several seconds.

WolframAlpha achieved the correct answer (as can be seen here: https://www.wolframalpha.com/input/?i=integrate%282*exp%28-sqrt%28x**2%2By**2%29%29%2F%28pi*sqrt%28x**2%2By**2%29%29%2C%28x%2C0%2Cinf%29%2C%28y%2C0%2Cinf%29).

WolframAlpha provided no details about how it solved the problem, but when solving by hand I would simply switch to polar coordinates: x = rcos(theta), y = rsin(theta), dx \* dy = r \* dr \* dtheta
The limits of integration for x and y are both from 0 to infinity, meaning they are restricted to the first quadrant, corresponding to a range of 0 to pi/2 for theta.

With the change of coordinates the problem becomes trivially easy, causing me to suspect that SymPy did not try a change of coordinates.
I do not know how to code a change of coordinates algorithmically, and a brief search on google scholar did not help. As many problems can be easily solved following such methods, developing & implementing algorithms would appear worthwhile, so long as they are not intractable.

