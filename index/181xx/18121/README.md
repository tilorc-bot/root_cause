# 18121: Implementing a new formula for eigenvectors and eigenvalues

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18121](https://github.com/sympy/sympy/issues/18121) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2019-12-24 |
| **Updated** | 2019-12-24 |

## Body

In https://github.com/sympy/sympy/pull/18049#issuecomment-568574365 @Pristine-Cat mentions an [article](https://www.quantamagazine.org/neutrinos-lead-to-unexpected-discovery-in-basic-math-20191113/) that a formula had been discovered for identities between eigenvectors and the eigenvalues of minors.

(Although in the paper, they clearly mention that the actual 'discovery' can be credited back to some other papers in 1934, but they state in the section 'sociology in science' that the actual problem is that it could not have been taught to wider audiences)

The actual paper is https://arxiv.org/pdf/1908.03795v2.pdf where the identity can be found
![image](https://user-images.githubusercontent.com/34944973/71423992-dbbef780-26d0-11ea-857f-bc1b6b7b8ef4.png)

However, there are limitations that 
1. It can only be applied to hermitian matrices.
2. It only can compute the squared-abs values of each components of the matrices.
3. The formula cannot be applied for eigenvalues with the algebraic multiplicity more than 1 
(The paper mentions it as a second degenerate case, and you can easily check that it zeros the both side of the identity)

For the second reason, it may not give much clue about the vectors with complex elements.
And for the third reason, it can even have some limitation that the eigenvectors for eigenvalues of multiplicity more than 1 should be computed in traditional way.

However, there can be some limited applications like, 
1. For real and symmetric matrices, the eigenvectors are guaranteed to be real and we can compute eigenvalues with `2^n` trials.
2. There can be some separate needs to compute mod-square of normalized eigenvectors, and this can succeed some symbolic computation while the traditional method could not.
(And the paper also mentions about some computational applications that can be derived from the identity)

I've migrated the discussions from #18049, and will see if anyone have ideas.
