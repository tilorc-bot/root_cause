# 18088: Lambdify should not rely on importing everything

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18088](https://github.com/sympy/sympy/issues/18088) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2019-12-20 |
| **Updated** | 2019-12-20 |

## Body

Lambdify had relied on copying everything from `numpy` and `scipy` namespace and overriding, but i thought that this can be a bad idea and could limit the extensibility since we have less control which library function it actually looks up for.
And it had made some issues with the recent updates in `tensorflow` and `scipy`.

I have also found some strange features in lambdify:

1. In the issue #15071, it had suggested that a user-defined `dot` function should be looked up automatically by `numpy.dot` even if the printer doesn't know how to print and the user had not provided any global namespace.

2. Lambdify can accept the keyword argument `printer` either as a callable, a `Printer` class, or a `Printer` instance. But if the printer is a callable, it would not be able to collect the `module_imports` for more concrete controls over the context.

3. I also find that lambdify had supported sympy outputs, but would it be any of use than making some unnoticeable slowdowns for the numeric workflow?

In my opinion, `lambdify` should only look up for `module_imports` from printers and should import only the needed functions from the external libraries for the best. But for the backward compatibility, we may still be able to support such messy imports if the user have not provided a good hint.

Though I'm not sure which would be a better idea. First would be using `fully_qualified_modules` and importing the external libraries as blackboxes, and the second one would be keeping the option but executing the respective import commands manually, though this had became complicated for `tensorflow` for now.
