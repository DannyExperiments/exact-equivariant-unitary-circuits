# Exact symmetric implementation of equivariant qubit unitaries

[![Repository verification](https://github.com/DannyExperiments/exact-equivariant-unitary-circuits/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/exact-equivariant-unitary-circuits/actions/workflows/verify.yml) [![Exact diagnostic](https://github.com/DannyExperiments/exact-equivariant-unitary-circuits/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/exact-equivariant-unitary-circuits/actions/workflows/diagnostics.yml) [![Partial Lean verification](https://github.com/DannyExperiments/exact-equivariant-unitary-circuits/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/exact-equivariant-unitary-circuits/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/exact-equivariant-unitary-circuits/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/exact-equivariant-unitary-circuits/actions/workflows/pdf.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24666143-blue)](https://doi.org/10.5281/zenodo.24666143)

Can any unitary commuting with a finite permutation group be realized by a circuit whose layers have that symmetry? A coherent group register routes arbitrary quantum data through symmetric copies of a circuit and returns every work qubit to zero.

[Paper (PDF)](paper/main.pdf) · [Proof](proof/PROOF.md) · [Original question](https://doi.org/10.4230/LIPIcs.ITCS.2026.35) · [Literature audit](audits/LITERATURE.md)

## Explore the proof in 3D

![Illustrated mathematical example](figures/guide.gif)

[Download the interactive guide](figures/guide.html) and open it locally to rotate the example.

The upper and lower routes represent the identity and the swap in a two-element group. On either flag branch, moving the qubits out and back conjugates the fixed circuit by that permutation.

## Verification

The partial Lean check covers reversibility of the two controlled XOR updates. [Replay instructions](REPRODUCIBILITY.md) · [Mathematical review](audits/REFEREE.md) · [AI disclosure](AI_DISCLOSURE.md)

## Quantitative companion

For the full permutation group, the worst-case exact gate count is Θ(n³). A separate construction uses O(n) scratch qubits with O(n^(9/2)) gates. These resource guarantees refer to different implementations with arbitrary one-qubit gates. [Companion proof](proof/PERMUTATION-SIZE.md) · [Independent audit and prior methods](audits/QUANTITATIVE-REVIEW.md)
