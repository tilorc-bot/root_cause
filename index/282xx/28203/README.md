# 28203: Unexpected line breaks in objects.inv file for multi-line figure labels of the documentation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28203](https://github.com/sympy/sympy/issues/28203) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-07-02 |
| **Updated** | 2025-07-02 |

## Body

Hello,

I've been using SymPy in a project and document it with pydoctor and got parsing failures as described
in the related [post](https://github.com/sympy/sympy/issues/23081#issuecomment-3024435722) of issue #23081 

In short, pydoctor fails reading SymPy objects.inv file on following lines:

> Failed to parse line "D arm." for https://docs.sympy.org/latest
> Failed to parse line "series element representing the tendon, CE is the contractile" for https://docs.sympy.org/latest
> Failed to parse line "element, EE is the parallel element representing the elasticity of" for https://docs.sympy.org/latest
> Failed to parse line "the muscle fibers, and DE is the damper." for https://docs.sympy.org/latest

which concern the labels of following figures:
- https://docs.sympy.org/latest/explanation/modules/physics/biomechanics/biomechanics.html#id17
- https://docs.sympy.org/latest/tutorials/physics/biomechanics/biomechanical-model-example.html#id4

Indeed in the related rst docmuentation files, the figure labels are multi-lines, which seems
to disturb pydoctor, sphobjinv and the library used to generate the SymPy objects.inv file. See:
- https://github.com/sympy/sympy/blob/5f6b06f6c275f707aaedc32afd858fd8d0faa460/doc/src/explanation/modules/physics/biomechanics/biomechanics.rst?plain=1#L469-L474
- https://github.com/sympy/sympy/blob/5f6b06f6c275f707aaedc32afd858fd8d0faa460/doc/src/tutorials/physics/biomechanics/biomechanical-model-example.rst?plain=1#L16-L19

Using sphobjinv to inspect the objects.inv file, no error is thrown but the faulty lines are truncated silently.
Try with: `sphobjinv co -u plain https://docs.sympy.org/latest/objects.inv out.txt`
Lines 6740 and 6741 of `out.txt` contain the truncated figure labels (only first line).

For sure this is not a big problem... but I guess that the fix is just to avoid multi-line figure labels in the documentation.
Only those two rst files seem concerned.


