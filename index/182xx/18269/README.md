# 18269: Scope of the crypto module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18269](https://github.com/sympy/sympy/issues/18269) |
| **State** | open |
| **Labels** | `Needs Decision`, `crypto` |
| **Opened** | 2020-01-08 |
| **Updated** | 2023-04-21 |

## Body

I think we should outline a scope for the crypto submodule, to clarify what sorts of things should and should not go in the package. 

Currently the [documentation of the module says](https://docs.sympy.org/1.5.1/modules/crypto.html) says

> **Warning** This module is intended for educational purposes only. Do not use the functions in this module for real cryptographic applications. If you wish to encrypt real data, we recommend using something like the cryptography module.

I've also stated my opinion on the [mailing list](https://groups.google.com/d/msg/sympy/7XMYGWk6vqM/U7PHoFpRAQAJ) that the for GSoC projects I'd prefer to see things in the crypto module that are useful outside of just crypto, but this doesn't necessarily need to be part of the general scope.

My main concern is that I don't want people to use the crypto module for actual cryptography, even despite the above warning. So I don't think we should implement any sort of "modern" cryptographic primitive.

What would be a good way to delimit what should and should not go in the module?
