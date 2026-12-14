# 27393: Adding Gradient, Divergence and Curl Calculations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27393](https://github.com/sympy/sympy/issues/27393) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-12-22 |
| **Updated** | 2024-12-22 |

## Body

The current implementation of the Quaternion Class in Sympy might lack support for field operations, such as gradient, divergence and curl. 
The proposed solution can be: 

- Computing the gradient of a quaternion field with respect to given symbolic variables. 
- Calculate the scalar divergence of a quaternion field. 
- Determine the curl of the vector part of a quaternion fiels field as a pure quaternion
