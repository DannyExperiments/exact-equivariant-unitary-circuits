# Claims and evidence

| Claim | Review scope | Evidence |
|---|---|---|
| Can any unitary commuting with a finite permutation group be realized by a circuit whose layers have that symmetry? A coherent group register routes arbitrary quantum data through symmetric copies of a circuit and returns every work qubit to zero. | Internally reviewed mathematical argument | [Proof](paper/main.pdf) |
| Reversibility of the two controlled xor updates | Machine-checked supporting lemma | [Lean](formalization/Supporting.lean) |
| Finite examples | Computational diagnostic | [Receipt](receipts/finite.txt) |
| Historical priority | Bounded source comparison | [Literature](audits/LITERATURE.md) |

The uncounted [quantitative supplement](proof/PERMUTATION-SIZE.md) has a separate [internal proof and source audit](audits/QUANTITATIVE-REVIEW.md). Its two time/space tradeoffs are distinct; its circuit construction is nonuniform.
