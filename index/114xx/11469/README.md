# 11469: bokeh plotting backend

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11469](https://github.com/sympy/sympy/issues/11469) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2016-08-03 |
| **Updated** | 2016-08-03 |

## Body

It would be nice to have a bokeh plotting backend (at least for 2d plots; I don't think they support 3d plots). Bokeh has a nice interactivity system where interaction on the Javascript frontend can send messages to the Python backend. This should make it not too difficult to do things like make plots that automatically render what is on the screen when you pan around.

Here is a simple example to show how to do a very basic plot in bokeh. Run this in the Jupyter notebook:

``` py
# Run this in a separate cell
import numpy as np
import bokeh.charts
from bokeh.io import output_notebook
from sympy import *
init_session()
output_notebook()
```

``` py
xvals = np.linspace(-10, 10, 1000)
f = lambdify(x, sin(x), 'numpy')
source = bokeh.models.ColumnDataSource(data=dict(x=xvals, y=f(xvals)))
plot = bokeh.plotting.figure()
line = plot.line('x', 'y', source=source)
bokeh.charts.show(plot)
```

This gives this:

<img width="546" alt="screenshot 2016-08-03 18 52 25" src="https://cloud.githubusercontent.com/assets/71486/17384629/6f24093a-59ab-11e6-9e64-947af4f1fb55.png">

