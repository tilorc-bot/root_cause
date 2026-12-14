# 25326: Restrict Inputs to only valid Transfer Functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25326](https://github.com/sympy/sympy/issues/25326) |
| **State** | open |
| **Labels** | `GSoC`, `physics.control` |
| **Opened** | 2023-07-05 |
| **Updated** | 2025-12-02 |

## Body

Adding from #23247 .
Right now the `TransferFunction ` class allows any expression to be input as a transfer function.
For linear systems without delays it is well known that inputs for numerator and denominator in a transfer function must be a valid polynomial . It is mentioned in the docstring for `TransferFunction` class itself. ( Even MATLAB and python-control enforce this by taking a list of coefficients as inputs)
```
Raises
    ======

    TypeError
        When ``var`` is not a Symbol or when ``num`` or ``den`` is not a
        number or a polynomial.
```
But SymPy accepts inputs like -
```
>>> t = TransferFunction(sin(s)**sin(s),s,s)  
>>> t = TransferFunction(2**s,1,s)    
```
The motivation for this could be that we want to allow time delay. 
A transfer function is created using the Laplace transform on the time domain and there is no function in the time domain that can give the examples I mention (not a possible syntax of transfer functions which can be checked using an `inverse_laplace_transform() `on these functions). I went through the MATLAB documentation on time delay and it's not feasible to make functions like these in MATLAB.

 I think we could do it like MATLAB (only allow time delay when a delay argument is given) - 
```
>> G = tf([1],[1 10],'InputDelay',2.1)

G =
                  1
  exp(-2.1*s) * ------
                s + 10
```
Otherwise catch if not polynomial with something like this - 
```
+        if (num.is_polynomial(var) is not True or den.is_polynomial(var) is not True):
+            raise TypeError("Numerator and Denominator of TransferFunction must be a polynomial")
```
