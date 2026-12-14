# 24610: Feature Proposal: Constant numeric values linked to `Symbol`s to improve codegen

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24610](https://github.com/sympy/sympy/issues/24610) |
| **State** | open |
| **Labels** | `CZI: Codegen/Biomech` |
| **Opened** | 2023-01-27 |
| **Updated** | 2023-02-05 |

## Body

I'd like to improve the ease with which expressions that involve symbols representing constant values can be codegened and evaluated, while also improving the efficiency of the codegened functions.

Consider the following example, which lambdifies the equation of motion for a simple pendulum and evaluates it's angular acceleration at a specific angle:
```python
>>> from sympy import symbols, sin, lambdify
>>> theta, g, l = symbols('theta g l')
>>> ddtheta = -(g / l) * sin(theta)
>>> ddtheta_callable = lambdify([theta, g, l], ddtheta)
>>> ddtheta_callable(0.1, -9.81, 1.0)
0.9793658173053843
```
where `theta` is the pendulum's angle to the vertical, `g` is the acceleration due to gravity, `l` is the pendulum's length, and `ddtheta` is the pendulum's angular acceleration.

It's likely that one would want to evaluate the `theta_callable` at many different values of `theta`, but would want to do so with consist values for `g` and `l`, e.g. `g = -9.81` and `l = 1.0` like in the example.

Alternatively, one could currently do:
```python
>>> from sympy import symbols, Float, sin, lambdify
>>> theta, g, l = symbols('theta g l')
>>> ddtheta = -(g / l) * sin(theta)
>>> ddtheta = ddtheta.subs({g: Float(-9.81), l: Float(1.0)})
>>> ddtheta_callable = lambdify([theta], ddtheta)
>>> ddtheta_callable(0.1)
0.9793658173053843
```

### Proposal 1

```python
>>> from sympy import Symbol, sin, lambdify
>>> theta = Symbol('theta')
>>> g = Symbol('g', constant=-9.81)
>>> l = Symbol('l', constant=1.0)
>>> ddtheta = -(g / l) * sin(theta)
>>> ddtheta_callable = lambdify([theta], ddtheta, constants=True)
>>> ddtheta_callable(0.1)
0.9793658173053843
```

Add a kwarg and property to `Symbol` that can store a numeric value. `lambdify` (and other codegen functions) could then use this during construction of the callable. The numeric values would not affect the symbolic properties of any SymPy expression and would only be used in codegen. 

Alternatively, if adding a new kwarg and property to `Symbol` is undesirable, a new subclass of `Symbol` could be created for this:
```python
>>> from sympy import Symbol, ConstantSymbol, sin, lambdify
>>> theta = Symbol('theta')
>>> g = ConstantSymbol('g', -9.81)
>>> l = ConstantSymbol('l', 1.0)
>>> ddtheta = -(g / l) * sin(theta)
>>> ddtheta_callable = lambdify([theta], ddtheta, constants=True)
>>> ddtheta_callable(0.1)
0.9793658173053843
```

The advantage of this feature is that it allows users to define their constant values alongside their symbols and not have to worry about manually tracking the mappings between symbols and their numeric values throughout their codegen.

### Proposal 2

```python
>>> from sympy import symbols, sin, lambdify
>>> theta, g, l = symbols('theta g l')
>>> ddtheta = -(g / l) * sin(theta)
>>> ddtheta_callable = lambdify([theta], ddtheta, constants={g: -9.81, l: 1.0})
>>> ddtheta_callable(0.1)
0.9793658173053843
```

This would allow mappings between symbols and constant numeric values to be specified at the codegen stage using numeric types, rather than having to preemptively substitute expressions using SymPy numeric types before a call to `lambdify`. I think this is cleaner syntactically.

### Questions

- Does anyone oppose either proposal 1 or  proposal 2? I'd like to implement both.
- For proposal 1, does anyone express a preference over extending `Symbol` or adding a subclass?
- Does anyone have any suggestions for alternative property/kwarg/class names that they think would be clearer?

Once I've received feedback from the SymPy community (assuming it's positive), I'll submit a PR.
