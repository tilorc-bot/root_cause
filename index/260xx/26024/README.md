# 26024: Expand documentation on requirements for LaTeX pretty printing - dvipng (and possibly other packages/executables) are needed

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26024](https://github.com/sympy/sympy/issues/26024) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2023-12-28 |
| **Updated** | 2024-01-10 |

## Body

The documentation on ["printing"][printing] currently just says that for LaTeX printing to work, you need to "have LaTeX installed":

[printing]: https://docs.sympy.org/latest/tutorials/intro-tutorial/printing.html

https://github.com/sympy/sympy/blob/8059df7394f648bf4be5a51752e6d343003c92e6/doc/src/tutorials/intro-tutorial/printing.rst?plain=1#L63

```rst
- In the IPython QTConsole, if `\mathrm{\LaTeX}` is installed, it will enable a printer
  that uses `\mathrm{\LaTeX}`.
```

However, it seems you also must have some DVI-related utilities installed (dvipng, and possibly others?) which aren't always included in a default LaTeX installation.

Could the documentation be expanded on, to clarify exactly what tools (latex, dvipng, etc) should be on the path in order for LaTeX printing to work? (I did take a look at the source code to see if I could figure this out myself, but didn't have much luck tracking down the exact requirements.)

This is more a request for enhancement of the documentation than a bug report, but nevertheless, I give a bug-style report showing that on some systems (Ubuntu, below; Alpine, to follow) a default LaTeX installation isn't sufficient to get LaTeX printing working. Explaining the requirements more fully might help users who are struggling to work out why it's not.

_Somewhat related bug report:_ https://github.com/sympy/sympy/issues/20495

### Operating system

Ubuntu 22.04.2, running kernel version 5.15.0. (Tested using a [generic/ubuntu2204](https://app.vagrantup.com/generic/boxes/ubuntu2204) Vagrant box.)

### Software versions

- LaTeX: Texlive version 2021.20220204-1, installed from default Ubuntu APT repositories.
- Python: version 3.10.6, installed from default Ubuntu APT repositories.
- Qtconsole: version 5.5.1, installed using `pip`.
- Jupyter: version 1.0.0, installed using `pip`.
- SymPy: version 1.12, installed using `pip`.


### Steps to reproduce

1.  Install LaTeX, qtconsole, and sympy.

    ```bash
    $ sudo apt-get install --no-install-recommends \
        python3-pip         \
        python3-pyqt5       \
        python3-pyqt5.qtsvg \
        texlive
    $ python3 -m pip install --upgrade pip wheel PyQt5 qtconsole jupyter sympy
    ```

    (Also, if running in a VM, ensure X forwarding works, if needed, and adjust the PATH: `export PATH=~/.local/bin:$PATH`.)

2.  Run the Qtconsole:

    ```bash
    $ jupyter qtconsole
    ```

3.  In the Qtconsole, execute the following Python code (adapted from [the "printing" documentation][printing-rst]):

    ```python
    >>> from sympy import *
    >>> init_printing()
    >>> x = symbols('x')
    >>> Integral(sqrt(1/x), x)
    ```


[printing-rst]: https://github.com/sympy/sympy/blob/8059df7394f648bf4be5a51752e6d343003c92e6/doc/src/tutorials/intro-tutorial/printing.rst

### Expected behaviour (if a default install of LaTeX were sufficient)

The LaTeX printer should be used to display the integral.

### Actual behaviour

The Unicode printer is used to display the integral:

```text
⌠           
⎮     ___   
⎮    ╱ 1    
⎮   ╱  ─  dx
⎮ ╲╱   x    
⌡ 
```

### Additional comments

In order to get LaTeX printing to work, I initially thought, from looking at the doctest requirements here:

https://github.com/sympy/sympy/blob/c81c8169142f14a1b427664e073cde196f111d53/sympy/printing/preview.py#L150

that simply installing dvipng (with `sudo apt-get install -y --no-install-recommends dvipng`) might be enough to enable LaTeX printing, but that appears not to be the case. (Note that installing dvipng also pulls in ghostscript and a bunch of other graphics libraries.)

It seems one has to install texlive-latex-extra:

```bash
$ sudo apt install --no-install-recommends  texlive-latex-extra
```

This pulls in a whole swathe of other packages and executables; I wasn't able to determine which ones actually fix the problem, but once it's done, LaTeX printing works.

If someone knowledgeable could expand on exactly what the prerequisites are for LaTeX printing, I think that would be a great enhancement to the documentation.











