# 22411: [Enhancement] Adding the Super Square-Root (ssrt(z)), The 2nd Tetration of x (exp_x(2), x^x), Infinite Power-Tower (exp_z(oo)), and Infinite Super-Root (srt_oo(z)).

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22411](https://github.com/sympy/sympy/issues/22411) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2021-11-03 |
| **Updated** | 2021-11-04 |

## Body

I think some—at least primitive—support for these functions are due. They do have simple enough closed solutions. 
Allow me to give so definitions (For the guy browsing in 3045 ;)):

Tetration:
<img src="https://latex.codecogs.com/svg.latex?a%7B%5Cuparrow%20%5Cuparrow%20%7Dn%3D%5Cexp%5E1_a%5Cleft%28n%5Cright%29%3D%5Cunderbrace%7Ba%5E%7Ba%5E%7B%5Ccdot%5E%7B%5Ccdot%5E%7Ba%7D%7D%7D%7D%7D_%7Bn%7D%3D%7B%5E%7Bn%7Da%7D%3D%7B%5Cbegin%7Bcases%7D-%5Cinfty%26%7B%5Ctext%7Bif%20%7D%7Dn%3D-2%5C%5C0%26%7B%5Ctext%7Bif%20%7D%7Dn%3D-1%5C%5C1%26%7B%5Ctext%7Bif%20%7D%7Dn%3D0%5C%5Ca%5E%7B%5Cleft%28%5E%7B%28n-1%29%7Da%5Cright%29%7D%26%7B%5Ctext%7Bif%20%7D%7Dn%3E0%5Cend%7Bcases%7D%7D">
Super Square-Root, the inverse of Tetration with respect to the base (Note: There are two real branches for this function. [Here](https://upload.wikimedia.org/wikipedia/commons/b/b4/The_graph_y_%3D_%E2%88%9Ax%28s%29.png) 
<img src="https://latex.codecogs.com/svg.latex?%5Cmathrm%7Bsrt%7D_2%28x%29%3D%5Csqrt%5B2%5D%7Bx%7D_%7Bs%7D%3D%5Cmathrm%7Bssrt%7D%28x%29%3De%5E%7BW%28%5Cln%28x%29%29%7D%3D%7B%5Cfrac%20%7B%5Cln%28x%29%7D%7BW%28%5Cln%28x%29%29%7D%7D">
Infinite Power-Tower:
<img src="https://latex.codecogs.com/svg.latex?%7B%7D%5E%7B%5Cinfty%7Dz%3D%5Cunderbrace%7Bz%5E%7Bz%5E%7B%5Ccdot%5E%7B%5Ccdot%5E%7B%5Ccdot%7D%7D%7D%7D%7D_%7B%5Cinfty%7D%3D%5Clim_%7Bx%5Cto%5Cinfty%7D%7B%7D%5E%7Bx%7Dz%3D%7B%5Cfrac%7B%5Cmathrm%7BW%7D%28-%5Cln%7Bz%7D%29%7D%7B-%5Cln%7Bz%7D%7D%7D">
Infinite Super-Root:
<img src="https://latex.codecogs.com/svg.latex?%7B%5Csqrt%5B%7B%5Cinfty%20%7D%5D%7Bx%7D%7D_%7Bs%7D%3Dx%5E%7B1/x%7D">
(Note: x<sup>x</sup> has been fairly studied compared to tetration as a whole)

Reasons to implement:
- Marks the start of an implementation of a "big number" handler.
- Marks the start of the implementation of tetration.
    - If you need reasons for tetration: [http://tetration.itgo.com/up/eng-tetration-paper.pdf](http://tetration.itgo.com/up/eng-tetration-paper.pdf).
- Finally they are functions found by climbing the hyper-operators tree.

Questions:

- Now that you can see that these functions (Super Square-Root, Infinite Power-Tower, Infinite Super-Root, and x<sup>x</sup>) can be implemented in at least a primitive way, are there any issues that would stop these from being implemented (The Super Square-Root I could see so issues with)? 
- Do you think I—only an armature python programmer (4ish years as a hobby & some formal Comp. Sci.)—write this pull request?
- If this is "agreed to" what other identities, rules, etc. do/would/should I need to give? 
- Am I missing anything (or did I do something incorrectly)? 
- Is this a issue that should be lodged with mpmath and when they implement it come back and add it?

-H.V.
