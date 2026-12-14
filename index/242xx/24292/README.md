# 24292: Multiple doctest failures when running doctests with pytest

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24292](https://github.com/sympy/sympy/issues/24292) |
| **State** | open |
| **Labels** | `CI`, `CZI: Codegen/Biomech`, `Testing` |
| **Opened** | 2022-11-21 |
| **Updated** | 2023-02-20 |

## Body

Running the doctests using `pytest --doctest-only` (requires [pytest-doctestplus](https://github.com/astropy/pytest-doctestplus)) results in multiple failures that do not occur when using the current `sympy.doctest()` function.

PR #24291 is investigating migration of all testing away from SymPy's test runner to pytest. Part of this move would require the doctests to be runnable using `pytest --doctest-only`. This issue is to make note of the current doctests that are failing, the reasons for the failures, and discussion around how these failures could be fixed.

#### Doctest failures

1. `sympy/integrals/integrals.py::sympy.integrals.integrals.Integral.as_sum`
- [ ] `Expected: True, Got: False`
2. `sympy/integrals/integrals.py::sympy.integrals.integrals.Integral.transform`
- [ ] `AttributeError: 'function' object has no attribute 'transform'`
3. `sympy/matrices/eigen.py::sympy.matrices.eigen._is_indefinite`4. 
- [ ] `ValueError: The TextBackend supports only expressions over a 1D range`
4. `sympy/matrices/eigen.py::sympy.matrices.eigen._is_negative_definite`
- [ ] `ValueError: The TextBackend supports only expressions over a 1D range`
5. `sympy/matrices/eigen.py::sympy.matrices.eigen._is_negative_semidefinite`
- [ ] `ValueError: The TextBackend supports only expressions over a 1D range`
6. `sympy/matrices/eigen.py::sympy.matrices.eigen._is_positive_definite`
- [ ] `ValueError: The TextBackend supports only expressions over a 1D range`
7. `sympy/matrices/eigen.py::sympy.matrices.eigen._is_positive_semidefinite`
- [ ] `ValueError: The TextBackend supports only expressions over a 1D range`
8. `sympy/matrices/matrices.py::sympy.matrices.matrices.MatrixEigen.is_indefinite`
- [ ] `ValueError: The TextBackend supports only expressions over a 1D range`
9. `sympy/matrices/matrices.py::sympy.matrices.matrices.MatrixEigen.is_negative_definite`
- [ ] `ValueError: The TextBackend supports only expressions over a 1D range`
10. `sympy/matrices/matrices.py::sympy.matrices.matrices.MatrixEigen.is_negative_semidefinite`
- [ ] `ValueError: The TextBackend supports only expressions over a 1D range`
11. `sympy/matrices/matrices.py::sympy.matrices.matrices.MatrixEigen.is_positive_definite`
- [ ] `ValueError: The TextBackend supports only expressions over a 1D range`
12. `sympy/matrices/matrices.py::sympy.matrices.matrices.MatrixEigen.is_positive_semidefinite`
- [ ] `ValueError: The TextBackend supports only expressions over a 1D range`
13. `sympy/parsing/latex/__init__.py::sympy.parsing.latex.parse_latex`
- [ ] `ImportError: LaTeX parsing requires the antlr4 Python package, provided by pip (antlr4-python3-runtime) or conda (antlr-python-runtime), version 4.11`
14. `sympy/physics/wigner.py::sympy.physics.wigner.gaunt`
- [ ] `Expected: 0.00689500421922113448..., Got: 0.006895004219221134484332976156744208248842039317638217822322799675`
15. `sympy/physics/wigner.py::sympy.physics.wigner.real_gaunt`
- [ ] `Expected: -0.00002480019791932209313156167..., Got: -0.00002480019791932209313156167176797577821140084216297395518482071448`
16. `sympy/physics/wigner.py::sympy.physics.wigner.wigner_9j`
- [ ] `Expected: 0.05555555..., Got: 0.05555555555555555555555555555555555555555555555555555555555555555`
17. `sympy/physics/continuum_mechanics/beam.py::sympy.physics.continuum_mechanics.beam.Beam.draw`
- [ ] `ValueError: The TextBackend supports only one graph per Plot.`
18. `sympy/physics/continuum_mechanics/beam.py::sympy.physics.continuum_mechanics.beam.Beam.plot_bending_moment`
- [ ] `NameError: name 'SingularityFunction' is not defined`
19. `sympy/physics/continuum_mechanics/beam.py::sympy.physics.continuum_mechanics.beam.Beam.plot_deflection`
- [ ] `NameError: name 'SingularityFunction' is not defined`
20. `sympy/physics/continuum_mechanics/beam.py::sympy.physics.continuum_mechanics.beam.Beam.plot_ild_moment`
- [ ] `TypeError: type numpy.ndarray doesn't define __round__ method`
21. `sympy/physics/continuum_mechanics/beam.py::sympy.physics.continuum_mechanics.beam.Beam.plot_ild_reactions`
- [ ] `ValueError: The TextBackend supports only one graph per Plot.`
22. `sympy/physics/continuum_mechanics/beam.py::sympy.physics.continuum_mechanics.beam.Beam.plot_ild_shear`
- [ ] `TypeError: type numpy.ndarray doesn't define __round__ method`
23. `sympy/physics/continuum_mechanics/beam.py::sympy.physics.continuum_mechanics.beam.Beam.plot_loading_results`
- [ ] `ValueError: The TextBackend supports only one graph per Plot.`
24. `sympy/physics/continuum_mechanics/beam.py::sympy.physics.continuum_mechanics.beam.Beam.plot_shear_force`
- [ ] `NameError: name 'SingularityFunction' is not defined`
25. `sympy/physics/continuum_mechanics/beam.py::sympy.physics.continuum_mechanics.beam.Beam.plot_shear_stress`
- [ ] `NameError: name 'SingularityFunction' is not defined`
26. `sympy/physics/continuum_mechanics/beam.py::sympy.physics.continuum_mechanics.beam.Beam.plot_slope`
- [ ] `NameError: name 'SingularityFunction' is not defined`
27. `sympy/physics/continuum_mechanics/beam.py::sympy.physics.continuum_mechanics.beam.Beam3D.plot_bending_moment`
- [ ] `ValueError: The TextBackend supports only one graph per Plot.`
28. `sympy/physics/continuum_mechanics/beam.py::sympy.physics.continuum_mechanics.beam.Beam3D.plot_deflection`
- [ ] `ValueError: The TextBackend supports only one graph per Plot.`
29. `sympy/physics/continuum_mechanics/beam.py::sympy.physics.continuum_mechanics.beam.Beam3D.plot_loading_results`
- [ ] `ValueError: The TextBackend supports only one graph per Plot.`
30. `sympy/physics/continuum_mechanics/beam.py::sympy.physics.continuum_mechanics.beam.Beam3D.plot_shear_force`
- [ ] `ValueError: The TextBackend supports only one graph per Plot.`
31. `sympy/physics/continuum_mechanics/beam.py::sympy.physics.continuum_mechanics.beam.Beam3D.plot_shear_stress`
- [ ] `ValueError: The TextBackend supports only one graph per Plot.`
32. `sympy/physics/continuum_mechanics/beam.py::sympy.physics.continuum_mechanics.beam.Beam3D.plot_slope`
- [ ] `ValueError: The TextBackend supports only one graph per Plot.`
33. `sympy/plotting/plot.py::sympy.plotting.plot.Plot.append`
- [ ] `ValueError: The TextBackend supports only one graph per Plot.`
34. `sympy/plotting/plot.py::sympy.plotting.plot.Plot.extend`
- [ ] `ValueError: The TextBackend supports only one graph per Plot.`
35. `sympy/plotting/plot.py::sympy.plotting.plot.PlotGrid`
- [ ] `ValueError: The TextBackend supports only one graph per Plot.`
36. `sympy/plotting/plot.py::sympy.plotting.plot.plot`
- [ ] `Expected: Plot object containing: [0]: cartesian line: x**2 for x over (-5.0, 5.0), Got: <FULL-PLOT> Plot object containing: [0]: cartesian line: x**2 for x over (-5.0, 5.0)`
37. `sympy/plotting/plot.py::sympy.plotting.plot.plot3d`
- [ ] `ValueError: The TextBackend supports only one graph per Plot.`
38. `sympy/plotting/plot.py::sympy.plotting.plot.plot3d_parametric_line`
- [ ] `ValueError: The TextBackend supports only one graph per Plot.`
39. `sympy/plotting/plot.py::sympy.plotting.plot.plot3d_parametric_surface`
- [ ] `ValueError: The TextBackend supports only one graph per Plot.`
40. `sympy/plotting/plot.py::sympy.plotting.plot.plot_parametric`
- [ ] `ValueError: The TextBackend supports only one graph per Plot.`
41. `sympy/plotting/plot_implicit.py::sympy.plotting.plot_implicit.plot_implicit`
- [ ] `ValueError: The TextBackend supports only one graph per Plot.`
42. `sympy/polys/numberfields/exceptions.py::sympy.polys.numberfields.exceptions.ClosureFailure`
- [ ] `Expected: <ExceptionInfo ClosureFailure('Element in QQ-span but not ZZ-span of this basis.')>, Got: <ExceptionInfo ClosureFailure('Element in QQ-span but not ZZ-span of this basis.') tblen=3>`
43. `sympy/printing/theanocode.py::sympy.printing.theanocode.theano_function`
- [ ] `ImportError: theano is required for theano_function`
44. `sympy/series/fourier.py::sympy.series.fourier.fourier_series`
- [ ] `ValueError: The TextBackend supports only one graph per Plot.`
45. `sympy/utilities/matchpy_connector.py::sympy.utilities.matchpy_connector.Replacer`
- [ ] `ModuleNotFoundError: No module named 'matchpy'`
