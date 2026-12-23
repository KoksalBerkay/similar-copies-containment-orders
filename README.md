# Similar Copies of a Convex Body as Containment Orders

Köksal Berkay Denktaş · [ORCID](https://orcid.org/0009-0008-9261-1007) · [Read the paper](paper/Denktas%20-%20Similar%20Copies%20of%20a%20Convex%20Body%20as%20Containment%20Orders.pdf) · [LaTeX](paper/paper.tex)

Can a single ellipse shape represent every finite partial order of order dimension at most three by containment? [Fishburn and Trotter](https://doi.org/10.1016/S0012-365X(00)00366-6) asked this question in 2002. The answer is yes for **every prescribed minor-to-major axis ratio strictly between zero and one**. The centers can all lie on one line. The ellipses may rotate and change size.

Take three linear orders whose intersection gives the poset. The construction uses the three ranks of each element to set the translation, scale and angle of its ellipse. A comparable pair gives a positive support gap in every direction. A rank that goes the wrong way gives a separating direction.

The paper also characterizes which compact convex bodies with nonempty interior work in any fixed Euclidean dimension at least two. Every such body except a Euclidean ball works under translations, positive uniform scaling and rotations. For each finite poset the similarities can be arbitrarily close to the identity. All required inclusions are strict interior containments. The ball obstruction is due to [Felsner, Fishburn and Trotter](https://doi.org/10.1016/S0012-365X(98)00314-8).

Order dimension refers to the number of linear orders. The collinear-center result concerns the planar ellipses. The general construction permits full translation freedom.

## Reproduce the checks

Use [Lean 4.36.0](lean-toolchain) and Python 3.10 or later with assertions enabled. Both programs use only their standard libraries. Run from the repository root with Lean on PATH, or set LEAN to the absolute path of the compiler.

```sh
./check.sh
```

- [ContainmentChecks.lean](ContainmentChecks.lean) proves the three separating inequalities on integer rank differences and a positive polynomial bound after clearing denominators for rational values of s. Six finite checks are also included. The script compares all ten [axiom reports](AXIOMS.txt).
- [verify.py](verify.py) tests 2,984 ellipse families. It uses a rational rotation with the same derivative at zero as the angle in the paper. In normalized coordinates the center is √2 times the stored vector. For inclusion it tests a positive-definite quadratic certificate on the disk of squared radius 1/2 after dividing the input by √2. For exclusion it compares supports exactly.
- [crosscheck.py](crosscheck.py) maps the products of three chains of lengths 2, 3 and 4 to rational squares as in the final example. It checks every ordered pair of distinct squares by testing all four vertices in the target frame.

The paper proves the continuous support estimates, the existence of a suitable motion for nonsmooth bodies and the representation theorems. The example parameters used by the programs are not claimed to work for every input.

## Build the paper

Using pdfLaTeX with the packages in the preamble (tested with TeX Live 2026), run from the repository root. Reproducing the same bytes depends on the TeX and font versions.

```sh
cd paper
export SOURCE_DATE_EPOCH=1797724800 FORCE_SOURCE_DATE=1
for pass in 1 2; do
  pdflatex -halt-on-error -interaction=nonstopmode paper.tex || exit 1
done
cmp paper.pdf 'Denktas - Similar Copies of a Convex Body as Containment Orders.pdf'
```

[Citation](CITATION.cff) · [Creative Commons Attribution 4.0 International](LICENSE)
