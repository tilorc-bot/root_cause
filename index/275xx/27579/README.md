# 27579: Give each function it's own page instead of having a giant page for each module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27579](https://github.com/sympy/sympy/issues/27579) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2025-02-10 |
| **Updated** | 2025-03-22 |

## Body

I've noticed that I have more trouble finding the documentation for particular SymPy functions than other software packages. I think part of the reason for this is the way SymPy's documentation is structured. 

Recently, I was looking for the documentation of the `has` method which I found out about through ChatGPT. When I search "sympy has" the first three links are:

- [Python | sympy.has() method](https://www.geeksforgeeks.org/python-sympy-has-method/) (GeeksforGeeks)
- [Core - SymPy 1.13.3 documentation](https://docs.sympy.org/latest/modules/core.html)
- [Basic Operations - SymPy 1.13.3 documentation](https://docs.sympy.org/latest/tutorials/intro-tutorial/basic_operations.html)
- [Matrices (linear algebra) - SymPy 1.13.3 documentation](https://docs.sympy.org/latest/modules/matrices/matrices.html)
- [sympy.functions.elementary.complexes.](https://docs.sympy.org/latest/modules/functions/elementary.html)

As a new user of SymPy, I might click on the GeeksforGeeks's page as it seems to be the most relevant result and it's also the first result. Unfortunately, GeeksforGeeks's documentation tends to be lacking. For example, it fails to mention or give any examples showing that `has` can take more than one argument.

The official documentation for `has` happens to be located in the second result, "Core - SymPy 1.13.3 documentation". However, upon clicking it one has to do a lot of searching to find it. I've found the best method for looking for the documentation of pages is command f searching for "has", which has 86 hits many of which do not refer to the function call and instead the English word "has".  I know I can scroll through the rightmost menu which contains a list of all of the functions described on the page, and this helps speed up the search a lot.

Anyway, this whole process of searching for `has`'s documentation has a lot more friction than it should. 

Generally, other software packages give each function its own documentation page. It's very easy to find the documentation for `FreeQ`, Mathematica's equivalent to `has` — the page for it is the first result of googling for "mathematica FreeQ".

If I want to find the documentation for the determinant function in NumPy and SciPy, it's also the first Google result. However, it's much harder to find for SymPy. The first five links that come up are:

- [Matrices - SymPy 1.13.3 documentation](https://docs.sympy.org/latest/tutorials/intro-tutorial/matrices.html)
- [Determinant using sympy - python](https://stackoverflow.com/questions/26798615/determinant-using-sympy) (Stack Overflow)
- [Python | sympy.det() method](https://www.geeksforgeeks.org/python-sympy-det-method/) (GeeksforGeeks)
- [How can we compute the symbolic determinant and ...](https://math.stackexchange.com/questions/4551564/how-can-we-compute-the-symbolic-determinant-and-permanent-in-sympy) (Math Stack Exchange)
- [Matrices (linear algebra) - SymPy 1.13.3 documentation](https://docs.sympy.org/latest/modules/matrices/matrices.html)

The first result is a tutorial which has some examples of how to find the determinant but this tutorial does not contain any links to `det`'s documentation. To get to the documentation for `det` you have to go to the fifth link, and then within that page search for the documentation for `det`. 
