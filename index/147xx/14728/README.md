# 14728: Wiki: Some improvements to Development Workflow Wiki 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14728](https://github.com/sympy/sympy/issues/14728) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2018-05-20 |
| **Updated** | 2019-02-10 |

## Body

I was following the Development Workflow Wiki page as I'm new to contributing to this project. It is a good source of knowledge for newbies. However, I found some outdated / misleading information in the [**Development Workflow**](https://github.com/sympy/sympy/wiki/Development-workflow) Wiki page, which can be fixed easily - 

* In the [**Set up Git - Clone SymPy**](https://github.com/sympy/sympy/wiki/Development-workflow#clone-sympy) section - The download size of SymPy should now be 88.5MB instead of 77MB.
* In the [**Setup Virtual Environments**](https://github.com/sympy/sympy/wiki/Development-workflow#set-up-virtual-environments) section - The `conda create -n sympy-dev-py27 python=2.7 mpmath` should also ideally include `numpy` package.
* In the [**Be sure that all tests pass**](https://github.com/sympy/sympy/wiki/Development-workflow#be-sure-that-all-tests-of-sympy-pass) section - A little info on what 's', 'f' and 'w' signify in the test case results would be good for new contributors.

I can fix these if you approve of these, although I might need some information about the last point. Let me know what suits you best.

