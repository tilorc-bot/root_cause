# 16816: Absence of some utility methods for Matrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16816](https://github.com/sympy/sympy/issues/16816) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2019-05-12 |
| **Updated** | 2019-05-13 |

## Body

<!-- The title above should be a short description of the issue. -->

#### Problem
I think that following utility methods aren't there for Matrices:
1. is_positive - To check whether each element of the Matrix is greater than 0.
2. is_positive_definite - To check whether the matrix is positive definite.
3. is_positive_semidefinite - To check whether the matrix is positive semi-definite

#### Example of problem
Below is given the `dir` of `Matrix`.
```
Python 3.6.7 (default, Oct 22 2018, 11:32:17) 
[GCC 8.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> from sympy import *
>>> M = Matrix([[1, 1, 2], [2 ,1 , 3], [3 , 1, 4]])
>>> dir(M)
['C', 'D', 'H', 'LDLdecomposition', 'LDLsolve', 'LUdecomposition', 'LUdecompositionFF', 'LUdecomposition_Simple', 'LUsolve', 'QRdecomposition', 'QRsolve', 'T', '_LDLdecomposition', '__abs__', '__add__', '__array__', '__array_priority__', '__class__', '__delattr__', '__dict__', '__dir__', '__div__', '__doc__', '__eq__', '__format__', '__ge__', '__getattr__', '__getattribute__', '__getitem__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__le__', '__len__', '__lt__', '__mathml__', '__matmul__', '__mod__', '__module__', '__mul__', '__ne__', '__neg__', '__new__', '__pow__', '__radd__', '__reduce__', '__reduce_ex__', '__repr__', '__rmatmul__', '__rmul__', '__rsub__', '__setattr__', '__setitem__', '__sizeof__', '__str__', '__sub__', '__subclasshook__', '__truediv__', '__weakref__', '_accept_eval_derivative', '_cache_eigenvects', '_cache_is_diagonalizable', '_cholesky', '_class_priority', '_diagonal_solve', '_diagonalize_clear_subproducts', '_diff_wrt', '_eval_Abs', '_eval_Mod', '_eval_add', '_eval_adjoint', '_eval_applyfunc', '_eval_as_real_imag', '_eval_atoms', '_eval_berkowitz_toeplitz_matrix', '_eval_berkowitz_vector', '_eval_col_del', '_eval_col_insert', '_eval_col_join', '_eval_col_op_add_multiple_to_other_col', '_eval_col_op_multiply_col_by_const', '_eval_col_op_swap', '_eval_conjugate', '_eval_derivative', '_eval_det_bareiss', '_eval_det_berkowitz', '_eval_det_lu', '_eval_determinant', '_eval_diag', '_eval_echelon_form', '_eval_extract', '_eval_eye', '_eval_free_symbols', '_eval_get_diag_blocks', '_eval_has', '_eval_inverse', '_eval_is_Identity', '_eval_is_anti_symmetric', '_eval_is_diagonal', '_eval_is_echelon', '_eval_is_lower', '_eval_is_lower_hessenberg', '_eval_is_matrix_hermitian', '_eval_is_symbolic', '_eval_is_symmetric', '_eval_is_upper_hessenberg', '_eval_is_zero', '_eval_jordan_block', '_eval_matrix_mul', '_eval_matrix_mul_elementwise', '_eval_matrix_rmul', '_eval_ones', '_eval_permute_cols', '_eval_permute_rows', '_eval_pow_by_recursion', '_eval_row_del', '_eval_row_insert', '_eval_row_join', '_eval_row_op_add_multiple_to_other_row', '_eval_row_op_multiply_row_by_const', '_eval_row_op_swap', '_eval_rref', '_eval_scalar_mul', '_eval_scalar_rmul', '_eval_simplify', '_eval_tolist', '_eval_trace', '_eval_transpose', '_eval_trigsimp', '_eval_values', '_eval_vec', '_eval_zeros', '_format_str', '_handle_creation_inputs', '_legacy_array_dot', '_lower_triangular_solve', '_mat', '_matrix_pow_by_jordan_blocks', '_new', '_normalize_op_args', '_op_priority', '_permute_complexity_right', '_repr_latex_', '_repr_latex_orig', '_row_reduce', '_setitem', '_simplify', '_sympify', '_upper_triangular_solve', '_visit_eval_derivative_array', '_visit_eval_derivative_scalar', 'add', 'adjoint', 'adjugate', 'applyfunc', 'as_immutable', 'as_mutable', 'as_real_imag', 'atoms', 'berkowitz', 'berkowitz_charpoly', 'berkowitz_det', 'berkowitz_eigenvals', 'berkowitz_minors', 'charpoly', 'cholesky', 'cholesky_solve', 'cofactor', 'cofactorMatrix', 'cofactor_matrix', 'col', 'col_del', 'col_insert', 'col_join', 'col_op', 'col_swap', 'cols', 'columnspace', 'condition_number', 'conjugate', 'copy', 'copyin_list', 'copyin_matrix', 'cross', 'det', 'det_LU_decomposition', 'det_bareis', 'det_bareiss', 'diag', 'diagonal', 'diagonal_solve', 'diagonalize', 'diff', 'doit', 'dot', 'dual', 'echelon_form', 'eigenvals', 'eigenvects', 'elementary_col_op', 'elementary_row_op', 'equals', 'evalf', 'exp', 'expand', 'extract', 'eye', 'fill', 'free_symbols', 'gauss_jordan_solve', 'get_diag_blocks', 'has', 'hstack', 'integrate', 'inv', 'inv_mod', 'inverse_ADJ', 'inverse_GE', 'inverse_LU', 'irregular', 'is_Identity', 'is_Matrix', 'is_MatrixExpr', 'is_anti_symmetric', 'is_diagonal', 'is_diagonalizable', 'is_echelon', 'is_hermitian', 'is_lower', 'is_lower_hessenberg', 'is_nilpotent', 'is_square', 'is_symbolic', 'is_symmetric', 'is_upper', 'is_upper_hessenberg', 'is_zero', 'jacobian', 'jordan_block', 'jordan_cell', 'jordan_cells', 'jordan_form', 'key2bounds', 'key2ij', 'left_eigenvects', 'limit', 'lower_triangular_solve', 'minor', 'minorEntry', 'minorMatrix', 'minor_submatrix', 'multiply', 'multiply_elementwise', 'n', 'norm', 'normalized', 'nullspace', 'ones', 'orthogonalize', 'permute', 'permuteBkwd', 'permuteFwd', 'permute_cols', 'permute_rows', 'pinv', 'pinv_solve', 'print_nonzero', 'project', 'rank', 'rank_decomposition', 'refine', 'replace', 'reshape', 'row', 'row_del', 'row_insert', 'row_join', 'row_op', 'row_swap', 'rows', 'rowspace', 'rref', 'shape', 'simplify', 'singular_values', 'solve', 'solve_least_squares', 'subs', 'table', 'tolist', 'trace', 'transpose', 'upper_triangular_solve', 'values', 'vec', 'vech', 'vstack', 'xreplace', 'zeros', 'zip_row_op']
```

#### Other comments/references
I observed that [this line](https://github.com/sympy/sympy/blob/master/sympy/stats/joint_rv_types.py#L82) checks that whether the matrix is positive definite. It would be better if a utility method is provided for such cases. 
If there is a way to check all the above mentioned properties using the currently available Matrix methods then please comment in the section and close the issue.
Thanks.
