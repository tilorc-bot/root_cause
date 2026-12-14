# 27272: Unable to build sympy.info docs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27272](https://github.com/sympy/sympy/issues/27272) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-11-18 |
| **Updated** | 2024-11-20 |

## Body

Hello.  I'm unsure what parts of my build environment are relevant to diagnosing this issue, so please let me know what info I can provide.

I'm attempting to build the docs in info format.  To that end, I've cloned this repo and run `cd doc; make -k info`

I see the warnings already identified in https://github.com/sympy/sympy/issues/26889 and a couple warnings about unreadable logo images, but I don't think those are problematic.  At the end of the build, I get the following output:

    The Texinfo files are in _build/texinfo.
    Run 'make' in that directory to run these through makeinfo
    (use 'make info' here to do that automatically).
    Running Texinfo files through makeinfo...
    make -C _build/texinfo info
    make[1]: Entering directory '/home/trevor/code/python-docs/sympy/doc/_build/texinfo'
    makeinfo --no-split -o 'sympy.info' 'sympy.texi'
    sympy.texi:280667: @menu reference to nonexistent node `0'
    make[1]: *** [Makefile:39: sympy.info] Error 1
    make[1]: Target 'info' not remade because of errors.
    make[1]: Leaving directory '/home/trevor/code/python-docs/sympy/doc/_build/texinfo'
    make: *** [Makefile:157: info] Error 2

I'm not familiar with the info format, but I can confirm that the generated sympy.texi file looks like this in the lines arround 280667:

    @node Python Module Index,Index,Contributing,Top
    @unnumbered Python Module Index
    
    
    @menu
    * sympy: 0. 
    * sympy.abc: 1. 
    * sympy.algebras: 2. 

Does this suggest a bug in the doc generation?  Or is my setup missing some step that makes this 'node 0' work as intended?
