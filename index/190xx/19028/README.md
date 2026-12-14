# 19028: common subexpression elimination (cse) gives different results between python 3.5 and 3.6 using sympy 1.5

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19028](https://github.com/sympy/sympy/issues/19028) |
| **State** | open |
| **Labels** | `codegen`, `simplify` |
| **Opened** | 2020-03-30 |
| **Updated** | 2020-09-05 |

## Body

I'm working on generating some C++ code for [chaste](https://chaste.cs.ox.ac.uk/trac) and have the equations in sympy. For a part of it I've created a jacobian which generally works as expected.
With this jacobian I'm doing a common term straction. My automatic tests are testing on python 3.5 and 3.6 with sympy 1.5 and in some cases there is a small difference between python 3.5 and 3.6. Which makes my test (comparing generated code against an expected static reference) fail. I tried sympy 1.5 and 1.5.1 both windows an linux and with settings `none` and `canonical`.

Is there a way I can prevent, or at least predict this difference in behaviour?

my code:
```
state_var_matrix = sp.Matrix(self._state_vars)
derivative_eq_matrix = sp.Matrix(derivative_eqs)
jacobian_matrix = derivative_eq_matrix.jacobian(state_var_matrix)
jacobian_equations, jacobian_matrix = sp.cse(jacobian_matrix, order='canonical')
```

generated C++ code looks like this:
```
const double var_x0 = exp(0.03743720055088938 * var_chaste_interface__COMPUTE_CONCENTRATION_AND_VOLTAGE_DERIVATIVES__V);
const double var_x1 = var_x0 * var_chaste_interface__COMPUTE_CONCENTRATION_AND_VOLTAGE_DERIVATIVES__Ki;
....
        // Matrix entries
iJth(rJacobian, 0, 0) = mSetVoltageDerivativeToZero ? 0.0 : (((var_x64) ? (var_x12 + var_x61 - var_x16 - var_x8) : (var_x61 - 1.3022579767677208e-6 * var_x66 + var_x12 * var_x65 - var_x16 * var_x65 - var_x65 * var_x8)));
....
```
In one of the 2 test cases where there is a difference the difference is:
`const double var_x369 = 1.7628212752661065e-7 * var_x368;`
which is a term extracted using python 3.6 but when using python 3.5 this term is left in the original equations.




