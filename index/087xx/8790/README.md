# 8790: Add detailed instructions for developing SymPy with Conda

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8790](https://github.com/sympy/sympy/issues/8790) |
| **State** | open |
| **Labels** | `external` |
| **Opened** | 2015-01-09 |
| **Updated** | 2019-03-22 |

## Body

```
$ wget http://repo.continuum.io/miniconda/Miniconda-3.7.0-Linux-x86_64.sh
$ bash Miniconda-3.7.0-Linux-x86_64.sh # install into /local/certik/miniconda
$ cd ~/bin
$ ln -s /local/certik/miniconda/bin/conda .
$ ln -s /local/certik/miniconda/bin/activate .
$ ln -s /local/certik/miniconda/bin/deactivate .
```

Add `~/bin` into my $PATH in `.bashrc`.

Then let's create a Python 3.4 environment and activate it:

```
$ conda create -n py34 python=3.4 anaconda
$ source activate py34
```

Finally, let's add mpmath to it, so that we can use sympy:

```
$ conda install mpmath
Fetching package metadata: ..
Error: No packages found in current linux-64 channels matching: mpmath

Did you mean one of these?

    llvmmath

You can search for this package on Binstar with

    binstar search -t conda mpmath
```

So this currently fails. We can search on binstar, as it suggests:

```
$ binstar search -t conda mpmath
Run 'binstar show <USER/PACKAGE>' to get more details:
Packages:
                          Name | Access       | Package Types   | Summary             
     ------------------------- | ------------ | --------------- | --------------------
               asmeurer/mpmath | public       | conda           | Python library for arbitrary-precision floating-point arithmetic
                   auto/mpmath | published    | conda           | http://mpmath.googlecode.com
Found 2 packages
```

Then we do:

```
$ binstar show asmeurer/mpmath
Using binstar api site https://api.binstar.org
Name:    mpmath
Summary: Python library for arbitrary-precision floating-point arithmetic
Access:  public
Package Types:  conda
Versions:
   + 0.19

To install this package with conda run:
     conda install --channel https://conda.binstar.org/asmeurer mpmath
```

So finally, we can do:

```
$ conda install --channel https://conda.binstar.org/asmeurer mpmath
Fetching package metadata: ...
Error: No packages found in current linux-64 channels matching: mpmath

Did you mean one of these?

    llvmmath

You can search for this package on Binstar with

    binstar search -t conda mpmath
```

And it still fails, I assume because I use 64 bit linux? In any case, this needs to be fixed and step by step instructions added so that people can easily keep developing sympy.

